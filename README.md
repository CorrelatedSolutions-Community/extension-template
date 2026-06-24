# <Extension Name>

> One-sentence description of what this extension does.

**Target:** VIC-3D / VIC-2D / vicpyx · **Min. tested version:** `<e.g. VIC-3D 11>`
· **License:** MIT

_Community extension — not a supported Correlated Solutions product. Review the
source before installing. Use at your own risk._

## What it does

A short paragraph. What problem does it solve? What does it read, and what does
it output (file format, units, columns)?

![example output](docs/example.png)

## Install

1. Download `<extension>.zve` from the [Releases](../../releases) page.
2. In VIC, go to **Extensions → Install** and select the file.
3. _(If it needs extra packages, they're listed in `requirements.txt`.)_

## Use

Step-by-step: what to select, which menu item to run, what settings mean, what
you get back.

## Build from source

```bash
py package.py        # produces <extension>.zve using Python's zipfile
```

## Repo layout

```
config.json          # menu entry, app-type, args, inspector widgets
<extension>.py       # the code (pure functions + thin VIC wrapper)
help.html            # shown in VIC's help pane
requirements.txt     # optional extra packages
package.py           # builds the .zve
tests/               # offline unit tests (import the module without vicpyx)
```

## License

MIT — see [LICENSE](LICENSE).
