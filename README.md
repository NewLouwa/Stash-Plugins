# Stash plugins by NewLouwa

English · [Français](fr/README.md)

Find overlapping clips, switch audio tracks or organize tags. Add one independent source to Stash, then install only the tools you need.

[Browse plugins](#catalog) · [Install](#install) · [Requirements](#requirements) · [Troubleshooting](#troubleshooting) · [ZIP](#manual-fallback)

![Better Tag installed above the expanded NewLouwa source with Discovery, Giffy and Movies Toolkit](docs/manager.png)

*Installed plugins appear at the top. Expand NewLouwa below to see what else you can add.*

## Install

Open **Settings → Plugins → Available Plugins → Add source**. Enter **NewLouwa** for the name and **newlouwa** for the local path. Paste this source URL.

```text
https://newlouwa.github.io/Stash-Plugins/index.yml
```

![Add source dialog with the NewLouwa name, index URL and local path](docs/source.png)

*Choose Confirm once. If NewLouwa already exists, keep its local path and skip this step.*

### Try Better Tag

1. Expand **NewLouwa**, select **Better Tag** and click **Install**.
2. Refresh the page. Confirm that **Better Tag** appears under **Installed Plugins** with a version number.
3. Open [Better Tag](https://github.com/NewLouwa/BetterTag) for the tag review workflow.

**Updates** · In **Installed Plugins**, click **Check for updates**. Review beta and RC labels, select the desired packages and click **Update**.

![Empty update list with Show all beside the filter](docs/installed.png)

*No upgradable packages found? Choose Show all to return to the full list.*

Tested in an empty Stash 0.31.1 Docker instance with Better Tag 0.8.0. Adding the source, installing, reloading and checking for updates worked. No newer version was available. Check each project for compatibility.

### Try Giffy

If you want to try a release candidate, select **Giffy** alone. It requires no extra dependencies. After installation, open **GIFs** in the navigation grid to see indexed GIFs and WebM clips without an audio track. Check the version under **Installed Plugins**.

<details>
<summary>Check the installed version and update controls</summary>

![NewLouwa source and Giffy listed under Installed Plugins in an isolated Stash instance](assets/plugins.png)

**Lab check** — Stash 0.32.1 in Docker listed 14 plugins from an isolated catalog copy. The test installed Giffy 0.4.1 from a test index, upgraded it to 1.0.0-rc.2 and uninstalled it. Other plugins were outside this test.

</details>

## Catalog

**Compare clips** with Partial Duplicate Checker. **Match films to scenes** with Movies Toolkit. **Browse short loops** with Giffy. Check the requirements below before installing server tools.

| Plugin | Category | Purpose |
| --- | --- | --- |
| [Better Tag](https://github.com/NewLouwa/BetterTag) | Video | Edit scene tags, review duplicates and filter collections. |
| [BetterPlayer](https://github.com/NewLouwa/StashBetterPlayer) | Video | Select audio tracks and subtitles, display MKV badges and filter the library. |
| [Stash Discovery](https://github.com/NewLouwa/StashDiscovery) | Video | Personalized recommendations, similar scenes and viewing recaps. |
| [Giffy (RC)](https://github.com/NewLouwa/Giffy) | GIFs | Browse GIFs and silent WebM clips, play slideshows and select items across pages. |
| [Stash Audio](https://github.com/NewLouwa/StashAudio) | Audio | Browse audio-only MP3 and MP4 scenes and manage cover art and performers. |
| [Movies Toolkit](https://github.com/NewLouwa/stash-movies-toolkit) | Films | Identify movies and match scenes. |
| [Storage Bar (ZIP)](packages/storage-bar-0.5.0.zip) | Storage | See usage per volume in Settings and browse files by category. Requires Python 3.9 or later. |
| [Partial Duplicate Checker](https://github.com/NewLouwa/PartialDupChecker) | Video | Compare clips and partial duplicates. |
| [Reencode](https://github.com/NewLouwa/StashReencode) | Video | Estimate savings, compare quality and create HEVC copies. |
| [Performer Duplicates](https://github.com/NewLouwa/StashPerformerDuplicates) | Performers | Find performers entered twice and merge them after a full preview. Requires Stash 0.31 or later. |
| [Source Watermark Detector](https://github.com/NewLouwa/SourceWatermarkDetector) | OCR | Identify studios from watermarks. |
| [Photo Review](https://github.com/NewLouwa/StashPhotoReview) | Photos | Review images and galleries (beta). |
| [MEGA Import](https://github.com/NewLouwa/Mega_Import_Plugin) | Import | Import files from MEGA. Install Python dependencies first. |
| [Hide Donate](https://github.com/NewLouwa/StashHideDonate) | UI | Hide the donation link. |
| [Stash Ember](https://github.com/NewLouwa/StashEmber) | UI | Black and orange theme with compact grid and profile banners. No required plugins. |
| [Stash Custom Links](https://github.com/NewLouwa/StashCustomLinks) | UI | Add navigation shortcuts. |

[Watch the Stash Discovery demo with fictional data](https://raw.githubusercontent.com/NewLouwa/StashDiscovery/v0.8.0/docs/wrapped-en.gif)

## Troubleshooting

- **Empty source** — Check the URL from the Stash host or container. It needs access to the index and ZIP files.
- **Already installed manually** — Back up settings and plugin files before switching. Avoid duplicate installations.
- **Update missing** — Check the source and installed version. Manually extracted copies require manual updates.
- **A task fails** — Check Settings → Logs and the dependencies below. Remove private details from logs before sharing them.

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
- **Reencode** requires Python 3.10+, FFmpeg 8 with libx265 and SSIM, and a private writable output directory outside the library.
- **BetterPlayer, Movies Toolkit and Photo Review** use Python for server features. Metadata services may require separate API keys.

## Manual fallback

Find the plugin’s `path` in the [index](index.yml) and download that ZIP from [packages](packages). Verify its SHA-256, extract it to a dedicated folder under the Stash plugins directory and click **Reload plugins**. Update this copy manually.

## Local mirror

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
