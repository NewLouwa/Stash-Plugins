# Stash-Plugins

English · [Français](fr/README.md)

Add NewLouwa once, then choose and update individual plugins directly in Stash.

[Install](#install) · [Catalog](#catalog) · [Requirements](#requirements) · [Troubleshooting](#troubleshooting)

![Selecting Better Tag in the Stash catalog](docs/catalog-en.png)

*Only Better Tag is checked here. Each plugin installs independently.*

## Install

1. In **Settings → Plugins → Available Plugins**, add a source named **NewLouwa** with the local path **newlouwa**. Use this URL.

   ```text
   https://newlouwa.github.io/Stash-Plugins/index.yml
   ```

2. Expand **NewLouwa**, select the plugins you want and click **Install**. Refresh the page.
3. Under **Installed Plugins**, click **Check for updates**, select the versions you want and click **Update**. Check for beta and RC labels before confirming.

If the source already exists, keep its local path. Avoid installing a second copy of a manual installation. Back up settings and plugin files before migrating.

### Try Giffy first

If you want to try a release candidate, select **Giffy** alone. It requires no extra dependencies. After installation, open **GIFs** in the navigation grid to see indexed GIFs and WebM clips without an audio track. Check the version under **Installed Plugins**.

<details>
<summary>Check the installed version and update controls</summary>

![NewLouwa source and Giffy listed under Installed Plugins in an isolated Stash instance](assets/plugins.png)

</details>

## Catalog

| Plugin | Category | Purpose |
| --- | --- | --- |
| [Better Tag](https://github.com/NewLouwa/BetterTag) | Video | Filter scenes by file size and date added. |
| [BetterPlayer](packages/multitrack-0.9.1.zip) | Video | Select audio tracks and subtitles, display MKV badges and filter the library. |
| [Stash Discovery](https://github.com/NewLouwa/StashDiscovery) | Video | Personalized recommendations, similar scenes and viewing recaps. |
| [Giffy](https://github.com/NewLouwa/Giffy) | GIFs | Browse GIFs and silent WebM clips, play slideshows and select items across pages. |
| [Stash Audio](https://github.com/NewLouwa/StashAudio) | Audio | Browse audio-only MP3 and MP4 scenes and manage cover art and performers. |
| [Movies Toolkit](https://github.com/NewLouwa/stash-movies-toolkit) | Films | Identify movies and match scenes. |
| [Storage Bar](packages/storage-bar-0.5.0.zip) | Storage | See usage per volume in Settings and browse files by category. Requires Python 3.9 or later. |
| [Partial Duplicate Checker](https://github.com/NewLouwa/PartialDupChecker) | Video | Compare clips and partial duplicates. |
| [Source Watermark Detector](https://github.com/NewLouwa/SourceWatermarkDetector) | OCR | Identify studios from watermarks. |
| [Photo Review](https://github.com/NewLouwa/StashPhotoReview) | Photos | Review images and galleries (beta). |
| [MEGA Import](https://github.com/NewLouwa/Mega_Import_Plugin) | Import | Import files from MEGA. Install Python dependencies first. |
| [Hide Donate](https://github.com/NewLouwa/StashHideDonate) | UI | Hide the donation link. |
| [Stash Ember](https://github.com/NewLouwa/StashEmber) | UI | Black and orange theme with compact grid and profile banners. No required plugins. |
| [Stash Custom Links](https://github.com/NewLouwa/StashCustomLinks) | UI | Add navigation shortcuts. |

<details>
<summary>Watch the Stash Discovery Wrapped demo</summary>

Accelerated demo using 24 fictional scenes in an isolated Stash Docker instance.

![Wrapped showing three rankings, watch time and changes in preferences](https://raw.githubusercontent.com/NewLouwa/StashDiscovery/v0.8.0/docs/wrapped-en.gif)

</details>

## Requirements

### Alpine Docker · optional bundled dependencies

One image supplies dependencies for **MEGA Import**, **Source Watermark Detector** and **Partial Duplicate Checker**. Install and update the plugins from the NewLouwa source as usual.

1. Download and unpack the [repository](https://github.com/NewLouwa/Stash-Plugins/archive/refs/heads/main.zip). Run this command from its root.

```sh
docker build -t stash-with-plugins:v0.32.1 docker
```

2. For a Compose service already using official Stash v0.32.1 Alpine, back up your configuration and database. Change only the `image` value to `stash-with-plugins:v0.32.1`, keep your mounts and recreate the service. Save the previous image reference for rollback.
3. Install plugins in Stash. Sign in to MEGA only through its plugin. OCR includes Tesseract English data.

Tested on Linux x86-64. For other versions or custom builds, keep your base image and check compatibility in isolation before switching. The [Dockerfile](docker/Dockerfile) accepts `--build-arg STASH_IMAGE=…` for compatible Alpine bases. Rebuild when changing bases or dependencies.

### Without this image

Install dependencies in the environment running Stash.

- **MEGA Import** uses Python, `mega.py`, Requests and PyCryptodome. See the [installation guide](https://github.com/NewLouwa/Mega_Import_Plugin/blob/main/INSTALL.md) for Tenacity compatibility.
- **Source Watermark Detector** needs Tesseract with the relevant language packs, Pillow, pytesseract and Requests.
- **Partial Duplicate Checker** uses FFmpeg, FFprobe, Python, `requests`, Pillow and NumPy in the Stash container. Bundled NumPy targets only Alpine x86-64 with CPython 3.12. For Python 3.14, install compatible libraries in your image. [Scheduled cleanup](https://github.com/NewLouwa/PartialDupChecker/blob/main/HELP.md#scheduled-cleanup) is optional. Back up the database and its `.trash` registry before switching sources.
- **BetterPlayer, Movies Toolkit and Photo Review** use Python for server features. Metadata services may require separate API keys.

## Troubleshooting

- **Empty catalog** — Check that the Stash server can reach the source URL, including from inside its Docker container.
- **Update missing** — Check the source and installed version. Manually extracted copies require manual updates.
- **Plugin installed but inactive** — Refresh the browser and check the dependencies in the environment running Stash.

**Lab check** — Stash 0.32.1 in Docker listed 14 plugins from an isolated catalog copy. The test installed Giffy 0.4.1 from a test index, upgraded it to 1.0.0-rc.2 and uninstalled it. Other plugins were outside this test.

### Manual fallback

Find the plugin’s `path` in the [index](index.yml) and download that ZIP from [packages](packages). Verify its SHA-256, extract it to a dedicated folder under the Stash plugins directory and click **Reload plugins**. Update this copy manually.

### Local mirror

1. Clone this repository on the machine running Stash. Run `python catalog.py serve` with Python 3.10 or newer. The server binds only to loopback and serves the verified index and current packages. Leave it running while installing or updating.
2. In **Settings → Plugins → Available Plugins**, add the source `http://127.0.0.1:18081/index.yml` with a distinct local path such as `newlouwa`.
3. Choose a plugin, click **Install** and refresh the browser. Manage updates and removal in **Installed Plugins**. Avoid installing a second copy of a plugin already installed manually.

The URL is resolved by Stash. In Docker, run the server in the same network namespace as Stash or serve only `index.yml` and `packages/` on a trusted private web server accessible to Stash. Do not put access tokens in the URL. Restart the local server after catalog changes.

## Maintain the source

Each plugin owns its source code. The catalog stores reviewed ZIPs, the pinned registry and a generated Stash [source index](index.yml). The archive must contain one plugin manifest (Movies Toolkit keeps its original nested folder) named after the plugin ID. Use simple top-level name and semantic version fields. Review the contents and verify the maintainer's SHA-256 before import. No dependencies outside the Python standard library are required.

```sh
python catalog.py add /path/to/plugin-1.0.0.zip --date "2026-12-17 14:00:00"
python catalog.py check
python -m unittest -v
```

Use the actual UTC release time. Never reuse a version for changed contents. Review and commit the ZIP, `plugins.json` and `index.yml` together. Restore a previous registry entry and run `python catalog.py build` to point back to a known archive. Reinstall that version if the client does not offer a downgrade.

The sync workflow checks published versions every three hours. Install updates from Stash when ready. See [release notes](RELEASING.md).

Catalog tooling uses the [MIT license](LICENSE). Each plugin retains its own license.
