# Changelog

## [1.10.1] - 2026-12-31
### Fixed
- Stale version markers aligned to the release: `public/style.css`
  header and `tools/sync_slice.py` gauge note (both said v1.9.0),
  `APP-README.md`, and the rebuilt slice note. Version bumped in
  `.version`, `public/index.html`, `public/dashboard.js` and
  `public/sw.js` (cache `maps-v1.10.1`).
### Added
- `tools/check_release_parity.py`: checks every local version marker
  against `.version` and the top CHANGELOG entry. With `--live` it also
  compares the apex page and the github.io mirror, checks the key assets
  answer 200, and reports whether the apex wrapper injects the
  service-worker retirement script (`data-sw-retire`).
- `.github/workflows/release-parity.yml`: runs the local check on pull
  requests to `main`.
- `agent.md`: rigid working rules (SOP) for this repo — PR only, one
  pending PR at a time, preview before deploy, one approval bundle,
  CHANGELOG/README/agent.md in the same PR, +0.0.1 per release, rollback
  in the PR, 4h idle auto-merge, Muse messenger until the Muse Chats API
  and WebMCP manifest are published.
Counts and surface unchanged (59, 44/59, 0/59 + four chains, layers 5,
tithe 36/~119 ac, A ~7.2-7.3/B 5.30, 2/4).

## [1.10.0] - 2026-12-28
### Added
- Federated catalogue slice (public/data/catalogue-slice.json): the 44
  central-catalogue records pertaining to maps/parcels, reference +
  cached copy, centre wins, hash-checked by tools/sync_slice.py.
- Client-side cache (public/sw.js): dashboard shell + slice cache-first,
  so the dashboard opens when bucklerfamily.estate is down; modal as-of
  line shows slice sync date and labels stale data plainly.
Counts and surface unchanged (59, 44/59, 0/59 + four chains, layers 5,
tithe 36/~119 ac, A ~7.2-7.3/B 5.30, 2/4).


## [1.9.0] - 2026-12-27

### Changed
- Owner, 27 Dec 2026 (cedwyn-maps#23): the story is now the Wales 3D tour webapp. The existing maps story is archived to `archive/` (outside the served `public/` path, preserved not deleted) and no longer appears in the served app: no "Map story" button, no story player, film links or story-steps tile; `public/app.js` and `public/data/story.json` are archived stubs, `public/video/` redirects to https://bucklerfamily.estate/wales-3d/ .
- No rotate-your-phone prompt anywhere in the maps app, portrait or landscape.
- Banner ad at the very top promoting the Wales 3D tour, full width and 68px high like the Garden City flower banner, whole banner clickable to https://bucklerfamily.estate/wales-3d/ , over the held 1947 OS sheet image with a dark overlay.
- Modern gauges: gradient arc gauges with end dot, pill gradient bars with sheen, glass tiles with depth and lift; label + number only on the surface, modal detail unchanged. 11 tiles (story-steps and catalogue tiles removed with the story; remaining numbers/definitions unchanged: 59 identified, 44/59 placed, 0/59 complete + four chain bars, layers 5, tithe 36/~119 ac, Parcel A/B, 2/4 traced).

## [1.8.0] - 2026-12-27

### Added
- Map-data dashboard as the Map Room landing (owner request 27 Dec 2026, cedwyn-maps#23): label + gauge/bar + number only on the surface, detail in a modal per tile. Gauges: parcel references identified 59, outlines placed 44/59, complete records all four chains 0/59, four chain bars (occupancy, lordship, freeholder/owner, virtual freeholder/renter, track-coloured, faint segment = partial 1841 snapshot where held), map layers held 5, 1841 tithe plots John Williams 36 (~119 ac), Parcel A ~7.2-7.3 ac / Parcel B 5.30 ac bars (overlap never additive), Map Room outlines traced 2/4, story steps by base map (60), catalogue records cited 44. Deep link #dashboard; gauge button reopens it; "Map story" entry keeps the existing map browsing reachable and unchanged.
- Every number derived from held data (public/data/* here; cedwyn-wales-3d parcels59/tracks cross-referenced and named in modals; EV-0215). Per-parcel chain completeness is not recorded in held data, so complete-chain counts publish as 0/59 with the gaps named in the modals.

## [1.7.1] - 2026-10-24

### Fixed
- Correct the page metadata from 50 to 60 steps, matching `story.json`.
- Refresh the stylesheet cache key and align visible data/source version markers.

### Validated
- Parsed all 60 steps: 211 source references resolve against the 93-entry source catalogue; no missing source IDs were found.
- All four parcel GeoJSON features include a confidence property. Geometry and ownership interpretations were not independently re-surveyed in this release.
