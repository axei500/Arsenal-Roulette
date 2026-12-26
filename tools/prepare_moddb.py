"""Prepare an offline ModDB submission. No ModDB login or publishing operations."""
import argparse
import hashlib
from html import escape
import io
import json
import os
from pathlib import Path
import re
import stat
from string import Template
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import unquote
from urllib.request import urlopen
import zipfile

from installer_files import INSTALLER

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / ".github/moddb"
REPO = "axei500/Arsenal-Roulette"
GITHUB = f"https://github.com/{REPO}"
MODDB = "https://www.moddb.com/mods/stalker-anomaly/addons/add/"
VERSION = r"\d+\.\d+\.\d+(?:-(?:alpha|beta|rc)\.\d+)?"
MAX_BYTES = 64 * 1024 * 1024
ARTWORK = ("Arsenal-Roulette-Public-Beta.png", "Arsenal-Roulette-Emblem.png")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def published_asset(tag):
    """Fetch only a published player ZIP from the project's public GitHub release."""
    require(re.fullmatch("v" + VERSION, tag), "Expected a release tag such as v0.1.0-beta.1")
    meta = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/releases/tags/{tag}"], timeout=45))
    require(meta["tag_name"] == tag and not meta["draft"] and meta["published_at"],
            "The GitHub release must already be published.")
    # GitHub can normalize spaces to periods when naming uploaded files.
    pattern = r"Arsenal[ ._-]Roulette-" + re.escape(tag[1:]) + r"\.zip"
    matches = [a for a in meta["assets"] if re.fullmatch(pattern, a["name"])]
    require(len(matches) == 1, "Expected exactly one matching installer asset on this release.")
    asset = matches[0]
    url = asset["browser_download_url"]
    require(unquote(url) == f"{GITHUB}/releases/download/{tag}/{asset['name']}",
            "Unexpected GitHub release asset URL.")
    require(asset["state"] == "uploaded" and 0 < asset["size"] <= MAX_BYTES,
            "Incomplete or oversized release asset.")
    with urlopen(url, timeout=60) as response:
        payload = response.read(MAX_BYTES + 1)
    require(len(payload) == asset["size"], "Incomplete GitHub download.")
    if asset.get("digest"):
        require(asset["digest"] == "sha256:" + sha(payload), "GitHub asset digest mismatch.")
    return payload, url


def inspect_installer(payload):
    require(0 < len(payload) <= MAX_BYTES, "Expected the small MO2 installer ZIP.")
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        names = archive.namelist()
        require(len(names) == len(INSTALLER) and set(names) == INSTALLER,
                "Installer manifest mismatch. Use the MO2 ZIP, not the press kit or source ZIP.")
        require(sum(f.file_size for f in archive.infolist()) <= MAX_BYTES,
                "Unexpected unpacked installer size.")
        for f in archive.infolist():
            require(f.file_size and not stat.S_ISLNK(f.external_attr >> 16),
                    "Installer contains a link or empty file.")
        require(archive.testzip() is None, "Installer CRC failed.")
        license_line = archive.read("LICENSE.txt").decode("utf-8").splitlines()[0]
        match = re.fullmatch(r"Arsenal Roulette v(" + VERSION + ")", license_line)
        require(match, "Could not identify the installer version.")
        version = match[1]
        tag = "v" + version
        require(tag in archive.read("README.md").decode("utf-8")[:180] and
                f'report("{version} ' in archive.read("gamedata/scripts/gar_debug.script").decode("ascii"),
                "Installer documentation and runtime versions disagree.")
        changelog = archive.read("CHANGELOG.md").decode("utf-8")
        sections = re.split(r"(?m)^## ", changelog)
        notes = [part for part in sections if re.match(re.escape(tag) + r"(?:\s|$)", part)]
        require(len(notes) == 1, "Missing or ambiguous changelog entry for " + tag)
        return tag, notes[0].strip()


def plain(text):
    """Convert the release team's Markdown to text for the ModDB rich-text editor."""
    text = re.sub(r"\[([^\]]+)\]\((https://[^)]+)\)", r"\1 (\2)", text)
    text = re.sub(r"(?m)^#{1,4} ", "", text)
    return text.replace("**", "").replace(chr(96), "").strip()


def listing(tag, name, notes):
    folder = PAGES / tag
    text = (folder / "LISTING.md").read_text(encoding="utf-8")
    page = (folder / "MODDB.md").read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## (.+)\n", text)
    fields = dict(zip(parts[1::2], (plain(v) for v in parts[2::2])))
    require(tag in fields["Download title"] and tag in page[:180] and name in page,
            "Review the version and installer name in the ModDB templates.")
    require(fields["Source code"] == GITHUB and fields["Bug reports and feature requests"] == GITHUB + "/issues",
            "Review the repository links in LISTING.md.")
    fields["Full description"] = plain(page)
    fields["Changes in this version"] = plain(notes)
    return fields


def gallery(kit_path, folder, tag, digest):
    """Local option. Only named, captioned public images may leave the mixed press kit."""
    captions = (PAGES / tag / "CAPTIONS.md").read_text(encoding="utf-8")
    names = re.findall(r"(?m)^## (\d\d-[A-Za-z0-9-]+\.png)$", captions)
    require(names and len(set(names)) == len(names), "Review gallery captions.")
    with zipfile.ZipFile(kit_path) as kit:
        source = "Public/Installer/Arsenal Roulette-" + tag[1:] + ".zip"
        require(kit.getinfo(source).file_size <= MAX_BYTES and sha(kit.read(source)) == digest,
                "This press kit was made with a different installer.")
        hashes = dict(line.split("  ", 1)[::-1] for line in
                      kit.read("Private/Payload.sha256").decode("utf-8").splitlines())
        folder.mkdir()
        for name in names:
            key = "Public/Gallery/" + name
            require(kit.namelist().count(key) == 1 and kit.getinfo(key).file_size <= MAX_BYTES,
                    "Unexpected gallery entry for " + name)
            data = kit.read(key)
            require(data.startswith(b"\x89PNG\r\n\x1a\n") and sha(data) == hashes[key],
                    "Gallery checksum failed for " + name)
            (folder / name).write_bytes(data)
        (folder / "Captions.txt").write_text(plain(captions) + "\n", encoding="utf-8")
    return len(names)


def render(out, fields, name, tag, digest, ready, url, count):
    # All listing content is literal text, including when a release uses new markup.
    cards = []
    for key, value in fields.items():
        rows = min(14, max(1, len(value) // 75 + value.count("\n") + 1))
        cards.append(f'<section><label>{escape(key)}<textarea readonly rows="{rows}">'
                     f'{escape(value)}</textarea></label><button type="button">Copy</button></section>')
    template = Template((PAGES / "page.html").read_text(encoding="utf-8"))
    action = (f'<a class="action" href="{MODDB}" target="_blank" rel="noopener">Open ModDB form &#8599;</a>'
              if ready else '<span class="hold">Awaiting in-game test</span>')
    page = template.substitute(
        tag=escape(tag), name=escape(name), digest=digest, action=action,
        fields="\n".join(cards), image=ARTWORK[0],
        github=f'<a href="{escape(url)}">GitHub installer</a>' if url else "",
        gallery=f'<a href="Gallery/Captions.txt">{count} gallery images and captions</a>' if count else "")
    (out / "index.html").write_text(page, encoding="utf-8")
    (out / "Listing.txt").write_text(
        "\n\n".join(k.upper() + "\n" + v for k, v in fields.items()) + "\n", encoding="utf-8")


def prepare(args):
    out = args.out.resolve()
    require(not out.exists(), "Use a new output directory to avoid mixing builds.")
    if args.release:
        payload, url = published_asset(args.release)
    else:
        require(args.zip.stat().st_size <= MAX_BYTES, "Choose the standalone installer.")
        payload, url = args.zip.read_bytes(), ""
    digest = sha(payload)
    if args.tested_sha256 is not None:
        require(digest == args.tested_sha256.strip().lower(),
                "The installer differs from the tested ZIP. Check the source or test the new ZIP.")
    tag, notes = inspect_installer(payload)
    require(not args.release or tag == args.release, "The release tag and installer version differ.")
    name = "Arsenal Roulette-" + tag[1:] + ".zip"
    fields = listing(tag, name, notes)
    ready = args.tested_sha256 is not None
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out.parent) as temp:
        stage = Path(temp) / "handoff"
        (stage / "Installer").mkdir(parents=True)
        (stage / "Installer" / name).write_bytes(payload)
        require(sha((stage / "Installer" / name).read_bytes()) == digest, "Installer copy failed.")
        (stage / "Artwork").mkdir()
        for image in ARTWORK:
            data = (ROOT / "media" / image).read_bytes()
            require(data.startswith(b"\x89PNG\r\n\x1a\n"), "Missing artwork " + image)
            (stage / "Artwork" / image).write_bytes(data)
        count = gallery(args.kit, stage / "Gallery", tag, digest) if args.kit else 0
        render(stage, fields, name, tag, digest, ready, url, count)
        (stage / "SHA256SUMS.txt").write_text(f"{digest}  Installer/{name}\n", encoding="ascii")
        stage.rename(out)
    print(f"{tag} | {name} | SHA-256 {digest}")
    print("Prepared for manual submission." if ready else "Preview only. In-game test pending.")
    print(out / "index.html")
    if ready and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as file:
            print("tag=" + tag, file=file)
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as file:
            print(f"## ModDB files for {tag}\n\nInstaller: {name}\n\nSHA-256: {digest}\n", file=file)
            print("Extract the artifact and open index.html. Upload only the ZIP in Installer.", file=file)
            print(f"\n[Anomaly addon form]({MODDB}) · No submission has been made.", file=file)
            if url:
                print(f"\n[Original GitHub asset]({url})", file=file)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--zip", type=Path, help="Local MO2 installer")
    source.add_argument("--release", help="Published release tag to fetch with GitHub CLI")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preview", action="store_true", help="Review only, before playtesting")
    mode.add_argument("--tested-sha256", help="Full SHA-256 of the installer tested in GAMMA")
    parser.add_argument("--out", type=Path, required=True, help="New submission directory")
    parser.add_argument("--kit", type=Path, help="Optional matching local press kit for public screenshots")
    try:
        prepare(parser.parse_args())
    except (ValueError, KeyError, OSError, subprocess.SubprocessError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"ModDB preparation failed. {exc}\n")


if __name__ == "__main__":
    main()
