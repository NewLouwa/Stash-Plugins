# Release checklist

[Français](fr/RELEASING.md)

1. Confirm permission to distribute **each** included plugin, archive, screenshot and license. Review the tracked history for private metadata. Remove any package without clearance from the distribution snapshot.
2. Review the plugin's draft, compare checksums and test it in a disposable Stash instance. Never use a production library for a smoke test.
3. Use the manual import workflow for a published release or the local import command for private packages. Review changes, verify the entire catalog and merge only after approval.
4. For private tests keep serving the local index. Public hosting requires separate explicit approval. No workflow changes repository visibility or enables Pages.
5. Once authorized, serve the reviewed index with the packages directory at the same base URL. Verify installation, update and uninstall from a fresh Stash instance before announcing the source.
