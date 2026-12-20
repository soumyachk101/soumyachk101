# .github/workflows/

L2 | Parent: [../../AGENTS.md](../../AGENTS.md)

- `update-profile-art.yml` installs the snapshot and rendering dependencies. It checks Python and SVGs on pull requests with read access. Scheduled, manual and matching main pushes fetch data, render cards and recount the linked PRs. Tests run before the job commits any changed README, snapshots and artwork, including both language layouts.

[PROTOCOL]: Update this header on change, then check AGENTS.md
