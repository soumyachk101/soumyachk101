# soumyachk101 — GitHub profile artwork

Python 3.11 + SVG + GitHub Actions

- `README.md` embeds repository artwork and the hosted visitor counter. Its picture elements select the `#still` frame for reduced motion. Links around selected project cards identify the repositories for language statistics.
- `scripts/` fetches source records and generates the profile cards. See [scripts/AGENTS.md](scripts/AGENTS.md).
- `data/` stores the latest successful input for each statistics source. See [data/AGENTS.md](data/AGENTS.md).
- `assets/` holds project schematics and dock buttons. `badges/` holds link and achievement badges.
- `.github/workflows/update-profile-art.yml` fetches records, renders the SVGs and stages artwork changes for its hourly commit.
- Root SVGs are the profile panels. Root PNG and JPEG files supply award artwork and certificates.
