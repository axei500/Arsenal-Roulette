# Arsenal Roulette release workflow

The two workflows run independently. Neither creates a tag, publishes a GitHub release or submits anything to ModDB. No ModDB credentials belong in the repository or GitHub Actions.

## Build and playtest

1. **Build MO2 ZIP** runs on pushes and pull requests to main. It checks the files, builds a clean ZIP and runs both LuaJIT and Lua 5.3 against the extracted installer. When a listing exists for that version, the build also checks the offline preview.
2. To download an installer, run **Build MO2 ZIP** manually on main and select the option to keep the ZIP. GitHub keeps it for seven days. Signed-in users with read access can download workflow artifacts. For a private playtest, use the existing local ZIP or run `python -B tools/package.py` from the project root. The local builder writes to the parent folder and refuses to replace an existing ZIP.
3. Install that ZIP through MO2 on a copied GAMMA profile. Check stash inclusion, spins and rerolls, save and reload, and the X-Ray log. Hold the release if anything fails.
4. Save the SHA-256 of the file that passed the test. On Windows, run `Get-FileHash -Algorithm SHA256 -LiteralPath 'path to your installer.zip'` and copy the Hash value. Even a change to the included documentation will change the ZIP.

## Prepare ModDB release

After playtesting, open **Actions → Prepare ModDB release → Run workflow** on main. Enter the tested ZIP's SHA-256 and confirm the playtest.

- If the exact installer is already attached to a published GitHub release, enter its tag, for example `v0.1.0-beta.1`. The workflow retrieves the release asset and verifies its version and checksum. It ignores GitHub's automatic source archives.
- Otherwise leave the tag empty. The workflow rebuilds main and proceeds only when the bytes match the tested installer. If the hash differs, use the tested release asset or test the new build.

Download and extract the **ModDB-…-extract-first** artifact within seven days. Open **index.html** to copy the listing, download description and changelog. For the first release use the [Anomaly addon form](https://www.moddb.com/mods/stalker-anomaly/addons/add/). For later updates edit the existing listing. Upload **only the ZIP in Installer** as the addon file. Attach images separately. After publication download the hosted ZIP and compare its SHA-256 with **SHA256SUMS.txt**.

## Local preparation

From the repository root, use a fresh destination outside the checkout. The optional gallery import is local only. It accepts the named public screenshots from the matching press kit. Keep the complete press kit private.

```powershell
python -B tools/prepare_moddb.py --zip "../Arsenal Roulette-0.1.0-beta.1.zip" --preview --out "../ModDB/preview"
```

For a tested local ZIP, replace `--preview` with `--tested-sha256` followed by its saved hash and choose a new output directory. Add `--kit` followed by the matching press kit path for gallery images. The separate trailer stays outside the installer.

## Next version

Update the package version, runtime, license, player documents and changelog together. Create a folder under `.github/moddb/` named after the new tag. Review LISTING.md, MODDB.md and CAPTIONS.md for that release, including filenames and compatibility. Review the two public images in media. The workflow stops if the release version or installer name differs from the listing.
