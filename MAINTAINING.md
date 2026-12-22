# Maintaining this profile

## What updates itself

`.github/workflows/refresh.yml` runs `assets/refresh.py` every morning, or by hand from the Actions tab. It rewrites everything between each `<!-- auto:NAME -->` and `<!-- /auto:NAME -->` pair in `README.md`: both charts, the merged PR list, Anchor's release, module, test & decision-record counts, and the date at the bottom. Don't edit inside the markers, and keep the markers.

- A PR title that reads badly in the list gets a fix in `TITLES` in `assets/refresh.py`.
- The work tiles in the first chart are closed-source numbers, typed by hand in `WORK` in `assets/charts.py`. Its colours are checked for contrast and colour blindness.
- The merged badge comes straight from shields.io.
- PRs to my own account and to my `lumaviz` org don't count as upstream. For a new org, add `-org:NAME` to `MERGED` in `assets/refresh.py` and to the badge and the two search links in `README.md`.

Run it locally with `python3 assets/refresh.py` (needs a logged-in `gh` or a token in `GITHUB_TOKEN`).

## What's picked by hand

- The highlights table under "Open source".
- When the job search ends, remove the "Open to" line, the first "Right now" item and the first sentence of "Say hi".
