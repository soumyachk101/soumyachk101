# scripts/

L2 | Parent: [../AGENTS.md](../AGENTS.md)

- `bengal_print.py` supplies the portfolio colors, dotted background and chart headings. The figure helper embeds Fraunces 500 once per SVG and sets prominent counts with lining numerals.
- `fetch_contributions.py` parses dated GitHub calendar cells and validates the contribution snapshot.
- `fetch_languages.py` follows README links to public project repositories and fetches their current GitHub Linguist bytes. Demo and pull request links stay outside the totals.
- `fetch_leetcode.py` combines GraphQL difficulty counts, badges and calendar activity in the LeetCode snapshot.
- `kolkata.py` draws the serif headings, gold detail and dot field for the illustrated pages.
- `make_badges.py` draws seven navigation tabs and the blue and white portfolio buttons for projects, certificates and contact links.
- `make_buildathon_showcase.py` composes the DeepMind award photograph into its showcase PNG.
- `make_contribution_cards.py` draws the merged PRs listed in MERGES. Standalone SVGs in assets/ cover the remaining PRs.
- `make_footer_card.py` draws the portfolio paper plane over the daylight Howrah Bridge panorama.
- `make_hackathons_card.py` pairs the original Buildathon and SWOC thumbnails with two distinctions and four further events.
- `make_hero.py` sets the signature and GitHub cat stamp below the portfolio studio panorama. The four figures come from GitHub and LeetCode snapshots.
- `make_highlights_card.py` uses the portfolio tram route to connect four tools above two awards.
- `make_info_card.py` pairs the Ensembyte worktree and sync description with an uncaptioned Rasmancha illustration.
- `make_languages_card.py` uses public Linguist shares for a single segmented bar and five matching percentages.
- `make_project_cards.py` composes five book covers with summaries and workflow examples. Each project has a desktop and mobile edition.
- `make_swoc_showcase.py` frames the contributor badge in the SWOC showcase PNG.
- `portfolio_art.py` embeds local JPEG and WebP files by signature and reads the outlined Instrument Serif Italic signature.
- `profile_plate.py` validates snapshot counts and frames the postcard, honors and language panels with escaped copy.
- `project_demos.py` draws the example UI for each book in the project gallery. The samples contain no live account data.
- `rasmancha.py` projects the stepped roof and arched galleries of the Rasmancha into the Bishnupur postcard.
- `render_heatmap_svg.py` exposes build_svg for the live GitHub calendar and writes the offline version from the saved snapshot.
- `render_leetcode_badges_svg.py` presents the highest milestone beside the badge ledger and reuses the embedded PNGs by URL.
- `render_leetcode_svg.py` uses aligned numerals for solved totals and rank. Three bars compare each solved count to its difficulty catalog.
- `render_streak_cards.py` returns GitHub and LeetCode panels through build_github_svg and build_leetcode_svg. The CLI writes their local copies.
- `requirements.txt` lists the HTTP, HTML parsing and image libraries for GitHub Actions.
- `theme.py` provides SVG structure, font stacks and still targets. The archived PR art uses its graphite frame.
- `update_pr_summary.py` derives PR and project totals from the distinct GitHub links in the featured card and archive.

[PROTOCOL]: Update this header on change, then check AGENTS.md
