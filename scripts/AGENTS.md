# scripts/

L2 | Parent: [../AGENTS.md](../AGENTS.md)

- `fetch_contributions.py` parses dated GitHub calendar cells and validates the contribution snapshot.
- `fetch_leetcode.py` combines GraphQL difficulty counts, badges and calendar activity in the LeetCode snapshot.
- `fetch_languages.py` follows README project repository links for GitHub Linguist bytes. Demo cards can pin an existing record with its date. Pull requests stay outside the totals.
- `make_badges.py` draws 36px link badges with a separate icon for each destination.
- `make_buildathon_showcase.py` composes the DeepMind award photograph into its showcase PNG.
- `make_contribution_cards.py` pairs each merged PR with its description, repository and subject glyph. It renders the featured card and archive in assets/.
- `make_footer_card.py` draws the Howrah Bridge panorama beside the collaboration note.
- `make_hackathons_card.py` draws the cup and crystal for the two distinctions above four event entries.
- `make_hero.py` projects the layered SC processor and typesets GitHub and LeetCode totals.
- `make_highlights_card.py` combines four developer tools, two awards and five activity figures.
- `make_info_card.py` draws the globe, engineering profile and GitHub activity.
- `make_languages_card.py` converts the same validated shares into a 100-tile chart and a five-row legend. It labels pinned sources with their original dates.
- `make_project_cards.py` illustrates the architecture of five systems and draws three dock links.
- `make_swoc_showcase.py` frames the contributor badge in the SWOC showcase PNG.
- `render_heatmap_svg.py` aligns daily contribution cells and weekly totals on the same Sunday columns.
- `render_leetcode_badges_svg.py` places the highest milestone beside the badge ledger. It reuses embedded thumbnails by URL.
- `render_leetcode_svg.py` draws the solved mix as a dial. Three bars show progress within each difficulty.
- `render_streak_cards.py` draws GitHub activity for up to 28 days and the LeetCode record on split flaps.
- `requirements.txt` lists the HTTP, HTML parsing and image libraries for GitHub Actions.
- `profile_plate.py` validates snapshot counts and composes clipped panels with escaped text.
- `theme.py` supplies the graphite frame, palette and fonts. Motion stops on `#still` and the reduced-motion media query.

[PROTOCOL]: Update this header on change, then check AGENTS.md
