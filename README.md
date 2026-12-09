# Keyboard Settings for Alfred

Type **shortcuts** in Alfred and press Return to open the Keyboard page in System Settings. Click **Keyboard Shortcuts** there.

## Install

1. Use Alfred 5 or later with Powerpack, on macOS 13 or later.
2. Download [Keyboard-Settings.alfredworkflow](https://github.com/Bhron-LLC/alfred-keyboard-shortcuts/releases/latest/download/Keyboard-Settings.alfredworkflow).
3. Open the downloaded file to import it into Alfred.

The workflow adds a keyword alongside Alfred's built-in `keyboard` search result. It opens the Keyboard page; it does not open the Keyboard Shortcuts dialog automatically or change any shortcuts.

There are no runtime dependencies or permissions to grant. The workflow uses a Keyword input connected to Open URL, with the same Keyboard settings URL included in Alfred's built-in catalog.

## FAQ

**How do I open Keyboard Shortcuts settings on a Mac quickly?**
Type `shortcuts` in Alfred and press Return. System Settings opens on the Keyboard page; click Keyboard Shortcuts there.

**Why doesn't it open the Keyboard Shortcuts window directly?**
macOS has no direct link to that window, so the workflow takes you one click away from it.

More Mac tools from Bhron: [bhron.org/productivity](https://bhron.org/productivity/) · [all Bhron projects on GitHub](https://github.com/Bhron-LLC).

## Build

Python 3 is needed only to rebuild the package:

```sh
python3 build.py
```

To also reinstall the workflow on this Mac from its source:

```sh
python3 build.py --install
```

The package is written to `dist/Keyboard-Settings.alfredworkflow`.

Author: Samir. Published by Bhron, LLC under the [MIT License](LICENSE).
