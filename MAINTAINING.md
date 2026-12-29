# Maintaining this profile

## What updates itself

`.github/workflows/refresh.yml` runs `assets/refresh.py` every morning, or by hand from the Actions tab. It redraws the GitHub card (contributions, public repos and languages) and its alt text. Don't edit between the `<!-- auto:github-card -->` markers.

Run it locally with `python3 assets/refresh.py` (needs a logged-in `gh` or a token in `GITHUB_TOKEN`).

## What's edited by hand

- Everything else in `README.md`.
- "Products I've worked on" and "GitHub overview" sit between HTML comments, so either can be deleted in one go. The refresh does nothing once the card is gone.
- The "3+ years" in "About me" needs a look every September.
- When the job search ends, remove the "open to" line at the top, the location point's relocation and notice details, and the first sentence of "Say hi".
