# Release checklist

[Français](fr/RELEASING.md)

1. Confirm permission to distribute **each** included plugin, archive, screenshot and license. Review the tracked history for private metadata. Remove any package without clearance from the distribution snapshot.
2. Review the plugin's draft, compare checksums and test it in a disposable Stash instance. Never use a production library for a smoke test.
3. Sync plugin sources checks the public indexes and releases listed in `sync.py` every three hours. MEGA uses four runtime files from one main commit. BetterPlayer publishes directly here. To test locally install PyYAML, run `python sync.py`, then `python catalog.py check` and `python -m unittest`.
4. Increase both version and UTC publication date. Changed bytes for the same version, downgrades and bad checksums stop publication. Giffy and Photo Review may include prereleases. The workflow also supports manual dispatch.
5. Keep existing installation IDs and relative paths. Back up local data before migrating. Stash offers updates based on package dates. The catalog does not apply updates to servers.
