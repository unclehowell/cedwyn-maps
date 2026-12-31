# Changelog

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
