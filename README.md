# Pic Sync desktop downloads

This repository holds the GitHub Pages site and the GitHub Releases for the Pic Sync computer app. The phone app and the computer app live in [ericytsang/app.android.merged](https://github.com/ericytsang/app.android.merged).

The public page is [https://ericytsang.github.io/picsync/](https://ericytsang.github.io/picsync/).

The phone button “Send link to my computer” already shares that URL (`DesktopDownload.pageUrl`). This repository does not change that constant.

The repository is private. GitHub Pages on a private repository needs a paid plan (GitHub Pro, Team, or Enterprise). Until the repository is public, or that plan allows Pages, the URL above does not load for the public. The site files are in `docs/` either way.

## GitHub Pages

After this change is on `main`:

1. Open the repository Settings, then Pages.
2. Build and deployment: Deploy from a branch.
3. Branch: `main`. Folder: `/docs`. Save.

The published site is [https://ericytsang.github.io/picsync/](https://ericytsang.github.io/picsync/). `docs/.nojekyll` keeps GitHub from running Jekyll on the page.

## Publishing a release

Upload a release only when Eric asks, or when the Pic Sync work queue is drained. Do not build or upload on every merge of the app repository.

`<version>` is `picSyncVersionName` and `picSyncPackageVersion` in `app/picsync/version.gradle`. Both are `0.1.0` at the time of this page. The four file names are:

- `PicSync-<version>.msi`
- `PicSync-<version>.dmg`
- `PicSync-windows-x64-<version>.jar`
- `PicSync-macos-x64-<version>.jar`

Build them in `ericytsang/app.android.merged`.

On Windows, the installer and the Windows jar:

```
./gradlew :app:picsync:desktop:packageWindowsX64UberJar :app:picsync:desktop:packageMsi --quiet --console=plain
```

Take these files:

- `app/picsync/desktop/build/compose/jars/PicSync-windows-x64-<version>.jar`
- `app/picsync/desktop/build/compose/binaries/main/msi/PicSync-<version>.msi`

`packageMsi` runs on Windows only.

On macOS, the disk image and the Mac jar:

```
./gradlew :app:picsync:desktop:packageMacosX64UberJar :app:picsync:desktop:packageDmg --quiet --console=plain
```

Take these files:

- `app/picsync/desktop/build/compose/jars/PicSync-macos-x64-<version>.jar`
- `app/picsync/desktop/build/compose/binaries/main/dmg/PicSync-<version>.dmg`

`packageDmg` runs on macOS only. The Windows jar task can run on any system. The Mac jar task can run on any system.

Create a release at [https://github.com/ericytsang/picsync/releases/new](https://github.com/ericytsang/picsync/releases/new) and attach those files. The download page reads the latest release. When exactly one asset matches a row, that row’s link becomes the asset’s download URL and its label becomes the file name. When more than one asset matches a row, the page leaves the Releases link in place and says so.

The installers and jars are unsigned. SmartScreen and Gatekeeper warnings are expected. Do not attach a Microsoft Store package or a notarized Mac build.

## Check

From this repository:

```
python3 check_page.py
```

The check prints each artifact name and download link it measured on `docs/index.html`.
