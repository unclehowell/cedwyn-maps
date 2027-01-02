# maps.bucklerfamily.estate — Map Room

Cedwyn estate map-data dashboard: label + gauge/bar + number only on the
surface, detail in a modal per tile. v1.10.1: version markers aligned,
release parity check added, and agent.md working rules added (no count or
surface change); banner ad at the top
(full width, 68px) promoting the Wales 3D tour
(https://bucklerfamily.estate/wales-3d/); modern gradient gauges/bars;
11 tiles — parcel references identified 59, outlines placed 44/59,
complete records all four chains 0/59, four chain bars (occupancy,
lordship, freeholder/owner, virtual freeholder/renter), map layers
held 5, 1841 tithe plots John Williams 36 (~119 ac), Parcel A
~7.2-7.3 ac / Parcel B 5.30 ac, outlines traced 2/4. No
rotate-your-phone prompt.

The old narrated map story is archived in `archive/` (27 Dec 2026,
owner instruction), superseded by the Wales 3D tour; it no longer
appears in the served app.

- `public/index.html`, `public/dashboard.js`, `public/style.css`: the dashboard and banner.
- `public/data/parcels.geojson`: parcel outlines, each with a confidence field (traced from a source, or estimated) and how it was made.
- `public/data/central.json`: catalogue records synced for this room.
- `public/data/catalogue-slice.json`: catalogue slice (44 records), rebuilt by `tools/sync_slice.py` from the central catalogue cache.
- `public/sw.js`: client cache service worker (`maps-v1.10.1`).
- `tools/check_release_parity.py`: release parity check; local by default, `--live` also compares the apex page and the github.io mirror.
- `agent.md`: rigid working rules (SOP) for this repo: PR only, one pending PR at a time, preview before deploy, one approval bundle, +0.0.1 per release, rollback in the PR.
- `public/acreage-1939/`: Parcel A/B acreage page.
- `public/img/os*.webp`: Ordnance Survey sheets (six-inch 1878–79; 25-inch 1900, 1920, 1947), images from the National Library of Scotland, CC-BY.
- `archive/`: the archived story (steps, player, film page), preserved not deleted.

Static site: output `public/`, no build step; github.io mirror on the
`gh-pages` branch (snapshot, re-synced per release).

## Rights and licence

© Williams–Buckler family. All rights reserved. Licence terms apply.

The content and original code in this repository are not open source. You may read it, link to it and quote it fairly with credit. Any other copying, adaptation or commercial use (books, film, TV, documentary, podcasts, paid articles, AI training) needs a written licence first. Full terms: https://bucklerfamily.estate/licence/ · Apply: https://bucklerfamily.estate/enquire/ · See `LICENSE` and `NOTICE`. Third-party components keep their own licences.
