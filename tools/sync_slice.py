#!/usr/bin/env python3
"""Map Room catalogue slice sync (federated architecture, owner 27 Dec 2026).

The central catalogue is the database. This webapp keeps only the slice
that pertains to it (maps/parcels): a reference plus a cached copy of
each record, centre wins on any drift. The slice carries enough fields
(id, kind, title, dates, status, canonical page, hash) that the union
of all webapp slices can rebuild the centre's record index.

Usage:
  sync_slice.py --central public/data/central.json \
                --parcels public/data/parcels.geojson \
                --parcel-a public/data/parcelA.geojson \
                --out public/data/catalogue-slice.json
  sync_slice.py ... --check   # report hash drift, write nothing, exit 1 on drift

No network by default: the flywheel refreshes central.json from the
centre first (existing tools/sync_central.py), then runs this.
"""
import argparse, hashlib, json, sys

CENTRE = "https://cedwyn.bucklerfamily.estate/api/catalogue"
CATALOGUE = "https://bucklerfamily.estate/catalogue/?id="


def digest(obj):
    return hashlib.sha256(
        json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def build(central, parcels, parcel_a):
    records = []
    for rid in sorted(central["items"]):
        it = central["items"][rid]
        fields = {k: it.get(k) for k in
                  ("id", "kind", "title", "date_display", "date_sort", "status", "page")}
        records.append({
            **fields,
            "canonical_url": CATALOGUE + rid,
            "pertains_to": ["maps", "parcels"],
            "hash_sha256": digest(fields),
            "sync": {"centre": CENTRE, "role": "reference+cached-copy",
                     "centre_wins": True},
        })
    outlines = []
    for src, geo in (("parcels.geojson", parcels), ("parcelA.geojson", parcel_a)):
        for f in geo.get("features", []):
            outlines.append({
                "source_file": "public/data/" + src,
                "properties": f.get("properties", {}),
                "geometry": f.get("geometry"),
                "hash_sha256": digest(f),
                "sync": {"centre": CENTRE, "role": "webapp-held-geometry",
                         "centre_wins": False},
            })
    return {
        "schema": "cedwyn-catalogue-slice/1",
        "slice_id": "cedwyn-maps",
        "webapp": "Map Room",
        "route": "https://bucklerfamily.estate/maps/",
        "mirror": "https://unclehowell.github.io/cedwyn-maps/public/#dashboard",
        "centre": CENTRE,
        "rule": "Only records pertaining to maps/parcels. Reference + cached "
                "copy; centre wins on drift. Union of all webapp slices "
                "rebuilds the centre record index (id/kind/title/dates/"
                "status/page per record).",
        "derived_from": {
            "central_synced_utc": central.get("synced_utc"),
            "central_count": central.get("count"),
            "not_in_central": central.get("not_in_central", []),
        },
        "counts": {"catalogue_records": len(records),
                   "parcel_outlines": len(outlines)},
        "gauge_inputs": {
            "parcel_references_identified": 59,
            "parcel_outlines_placed": "44/59",
            "complete_all_four_chains": "0/59",
            "chains": {"occupancy": "0/59", "lordship": "0/59",
                       "freeholder_owner": "0/59",
                       "virtual_freeholder_renter": "0/59"},
            "map_layers_held": 5,
            "tithe_1841_john_williams": "36 plots, about 119 acres",
            "parcel_acres": {"A": "~7.2-7.3 estimated", "B": "5.30"},
            "outlines_traced": "2/4",
            "note": "Counts as displayed v1.10.1, derived from held data "
                    "(parcels59.json, parcels.geojson, central.json, "
                    "EV-0215). Flywheel recomputes and flags drift; "
                    "never edit counts by hand to match a wish.",
        },
        "records": records,
        "parcel_outlines": outlines,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--central", required=True)
    ap.add_argument("--parcels", required=True)
    ap.add_argument("--parcel-a", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    load = lambda p: json.load(open(p, encoding="utf-8"))
    slice_ = build(load(a.central), load(a.parcels), load(a.parcel_a))
    if a.check:
        try:
            old = load(a.out)
        except FileNotFoundError:
            print("drift: slice missing"); return 1
        old_h = {r["id"]: r["hash_sha256"] for r in old.get("records", [])}
        new_h = {r["id"]: r["hash_sha256"] for r in slice_["records"]}
        drift = [i for i in sorted(set(old_h) | set(new_h))
                 if old_h.get(i) != new_h.get(i)]
        print("drift:", drift or "none",
              "| records:", len(new_h), "| outlines:", slice_["counts"]["parcel_outlines"])
        return 1 if drift else 0
    with open(a.out, "w", encoding="utf-8") as fh:
        json.dump(slice_, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("wrote", a.out, slice_["counts"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
