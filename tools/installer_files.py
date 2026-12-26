"""The only documents and game files allowed in the MO2 installer."""

DOCUMENTS = {
    'README.md', 'CHANGELOG.md', 'LICENSE.txt',
    'docs/USER-GUIDE.md', 'docs/FAQ.md', 'docs/BUG-REPORT.txt',
}
RUNTIME = {
    'configs/arsenal_roulette/rules.ltx', 'configs/text/eng/st_gar.xml',
    'configs/ui/gar_manager.xml', 'scripts/modxml_map_spots_gar.script',
}
RUNTIME.update(f'scripts/gar_{s}.script' for s in (
    'catalogue', 'collection', 'database', 'debug', 'filters', 'labels', 'main', 'map', 'mcm',
    'new_game', 'ownership', 'randomizer', 'session', 'stash_ui', 'tracker', 'ui', 'wheel',
))
RUNTIME.update(f'textures/ui/gar/{name}.dds' for name in (
    'dial', 'disc', 'marker', 'mount', 'pointer', 'reel', 'shell', 'socket', 'tick',
))
INSTALLER = DOCUMENTS | {'gamedata/' + path for path in RUNTIME}
