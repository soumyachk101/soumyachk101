# soumyachk101 — GitHub profile artwork

Python 3.11 + self-contained SVG + GitHub Actions

- `README.md` uses a separate paragraph for each card. The navigation links and their targets share the user-content- prefix GitHub uses in rendered Markdown. The studio and temple illustrations connect Kolkata and Bishnupur. At 600px or less, each project and the language record switch to stacked previews. Four demo links share a row below the projects. The header, five activity panels and language chart use seven live cards under `soumya-leetcode.vercel.app/portfolio/`. The language card also has a mobile route. Hosted pictures select `?static=1` for reduced motion. Local pictures select `#still`. The classic service links sit below the activity section.
- [scripts/](scripts/AGENTS.md) reads the three snapshots, draws the panels and regenerates both artwork directories. Edit each generator before rendering its outputs. For hosted artwork, run `python sync_portfolio.py` in the adjacent soumya-leetcode checkout, then deploy that service.
- [data/](data/AGENTS.md) holds the last successful snapshots. The language chart counts linked GitHub project repositories. The fetcher excludes demos and PRs.
- [assets/](assets/AGENTS.md) holds project cards, merged PR artwork, the signature outline, the portfolio WebPs, the GitHub cat avatar and the licensed Fraunces numeral subset. Generators embed the artwork for offline rendering. [badges/](badges/AGENTS.md) holds section tabs, contact links, demo buttons and achievement badges.
- [tests/](tests/AGENTS.md) verifies the local embeds, live routes and standalone SVG references.
- [.github/workflows/](.github/workflows/AGENTS.md) checks pull requests with read access. Pushes to main and hourly runs refresh the snapshots, render the artwork and recount the distinct PR and repository links.
- Root SVGs supply local panels and offline copies of hosted cards. `divider.svg` remains available separately. Root PNG and JPEG files supply award artwork and certificates.
