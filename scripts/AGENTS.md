# scripts/

L2 | Parent: [../AGENTS.md](../AGENTS.md)

- `fetch_contributions.py` parses dated GitHub calendar cells and replaces the contribution snapshot after validation.
- `fetch_leetcode.py` combines GraphQL difficulty counts, badges and calendar activity into the LeetCode snapshot.
- `fetch_languages.py` follows the README project links and collects GitHub Linguist bytes for the language snapshot.
- `make_badges.py` draws link and achievement badges in `badges/`.
- `make_buildathon_showcase.py` composes the DeepMind award photograph into its showcase PNG.
- `make_footer_card.py` draws the footer contact panel.
- `make_hackathons_card.py` draws the selected honors and event log from editorial records.
- `make_hero.py` combines the orbit monogram with GitHub and LeetCode statistics.
- `make_highlights_card.py` draws selected work, distinctions and a summary of both activity sources.
- `make_info_card.py` draws the engineering dossier with GitHub totals and streak.
- `make_languages_card.py` uses the same snapshot shares for the radial language gauge, row labels and accessible description.
- `make_project_cards.py` draws project schematics and navigation buttons in `assets/`.
- `make_swoc_showcase.py` frames the contributor badge in the SWOC showcase PNG.
- `render_heatmap_svg.py` converts the daily contribution series into the heatmap and weekly chart.
- `render_leetcode_badges_svg.py` draws the earned medal ledger and reuses embedded thumbnails by source URL on later renders.
- `render_leetcode_svg.py` draws solved counts, rank and calendar activity.
- `render_streak_cards.py` draws the GitHub and LeetCode streak panels.
- `requirements.txt` lists the Python dependencies used by the artwork workflow.
- `profile_plate.py` supplies the graphite and pine frame, labels and one-shot reveal for the hero, honors, languages, footer and divider.
- `theme.py` supplies SVG frames, colors and typography for the remaining generators. Animated frames expose a `#still` fragment for reduced-motion embeds.

[PROTOCOL]: Update this header on change, then check AGENTS.md
