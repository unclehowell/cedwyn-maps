#!/usr/bin/env python3
"""Release parity check for the Map Room (cedwyn-maps).

Local run (default): every version marker in the repo must equal .version,
and the top CHANGELOG entry must name that version.

Live run (--live): also fetch the apex page and the github.io mirror and
compare their visible version and asset cache keys with .version, check
the key assets answer 200, and report whether the apex wrapper injects the
service-worker retirement script (data-sw-retire). Any mismatch exits 1.
"""
import argparse
import re
import sys
import urllib.error
import urllib.request

APEX = "https://bucklerfamily.estate/maps/"
MIRROR = "https://unclehowell.github.io/cedwyn-maps/public/"
ASSETS = ["style.css", "dashboard.js", "data/parcels.geojson",
          "data/catalogue-slice.json", "sw.js", "acreage-1939/"]
# Files whose content states its own version marker.
CONTENT_MARKERS = {
    "style.css": (r"Map Room v([0-9.]+)", "style.css header"),
    "dashboard.js": (r"Map Room dashboard v([0-9.]+)", "dashboard.js header"),
    "sw.js": (r'VERSION = "maps-v([0-9.]+)"', "sw.js cache VERSION"),
}


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def local_checks():
    version = read(".version").strip()
    fails = []

    def want(label, found, expected):
        if found != expected:
            fails.append("%s: found %r, expected %r" % (label, found, expected))

    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        fails.append(".version: %r is not MAJOR.MINOR.PATCH" % version)
    m = re.search(r"^## \[([0-9.]+)\]", read("CHANGELOG.md"), re.M)
    want("CHANGELOG.md top entry", m.group(1) if m else None, version)

    index = read("public/index.html")
    for pat, label in [
        (r"style\.css\?v=([0-9.]+)", "public/index.html style.css?v"),
        (r"dashboard\.js\?v=([0-9.]+)", "public/index.html dashboard.js?v"),
        (r"Map Room · v([0-9.]+)", "public/index.html footer"),
    ]:
        m = re.search(pat, index)
        want(label, m.group(1) if m else None, version)

    sw = read("public/sw.js")
    m = re.search(r'VERSION = "maps-v([0-9.]+)"', sw)
    want("public/sw.js cache VERSION", m.group(1) if m else None, version)
    for k in sorted(set(re.findall(r"\?v=([0-9.]+)", sw))):
        want("public/sw.js shell cache key", k, version)

    for path, pat, label in [
        ("public/dashboard.js", r"Map Room dashboard v([0-9.]+)", "public/dashboard.js header"),
        ("public/style.css", r"Map Room v([0-9.]+)", "public/style.css header"),
        ("tools/sync_slice.py", r"Counts as displayed v([0-9.]+)", "tools/sync_slice.py gauge note"),
        ("APP-README.md", r"modal per tile\. v([0-9.]+)", "APP-README.md version"),
    ]:
        m = re.search(pat, read(path))
        want(label, m.group(1) if m else None, version)

    m = re.search(r'"note": "Counts as displayed v([0-9.]+)',
                  read("public/data/catalogue-slice.json"))
    want("public/data/catalogue-slice.json note", m.group(1) if m else None, version)

    print("local version: %s" % version)
    for f in fails:
        print("FAIL local %s" % f)
    if not fails:
        print("PASS local markers match %s" % version)
    return version, fails


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": "cedwyn-maps-release-parity/1"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # network error, timeout
        return None, str(e)


def live_checks(url, label, version):
    fails = []
    notes = []

    def bad(msg):
        fails.append(msg)
        print("FAIL %s" % msg)

    status, body = fetch(url)
    if status != 200:
        bad("%s page HTTP %s %s" % (label, status, body[:120]))
        return fails, notes
    for pat, what in [
        (r"dashboard\.js\?v=([0-9.]+)", "dashboard.js?v"),
        (r"style\.css\?v=([0-9.]+)", "style.css?v"),
        (r"Map Room · v([0-9.]+)", "footer version"),
    ]:
        m = re.search(pat, body)
        got = m.group(1) if m else None
        if got != version:
            bad("%s page %s: found %r, expected %r" % (label, what, got, version))
        else:
            print("PASS %s page %s = %s" % (label, what, got))
    if re.search(r"data-sw-retire", body):
        notes.append("%s injects data-sw-retire (service workers unregistered and caches deleted on every load)" % label)
        print("NOTE %s injects data-sw-retire" % label)
    else:
        print("PASS %s has no data-sw-retire" % label)
    for asset in ASSETS:
        st, content = fetch(url + asset)
        if st != 200:
            bad("%s %s HTTP %s" % (label, asset, st))
            continue
        if asset in CONTENT_MARKERS:
            pat, what = CONTENT_MARKERS[asset]
            m = re.search(pat, content)
            got = m.group(1) if m else None
            if got != version:
                bad("%s %s %s: found %r, expected %r" % (label, asset, what, got, version))
                continue
        print("PASS %s %s HTTP 200%s" % (label, asset,
              " marker %s" % version if asset in CONTENT_MARKERS else ""))
    return fails, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--live", action="store_true", help="also check apex and github.io mirror")
    ap.add_argument("--apex", default=APEX)
    ap.add_argument("--mirror", default=MIRROR)
    a = ap.parse_args()

    version, fails = local_checks()
    if a.live:
        for url, label in [(a.apex, "apex"), (a.mirror, "mirror")]:
            lf, notes = live_checks(url, label, version)
            fails.extend(lf)
            if label == "apex" and notes:
                print("NOTE %s" % notes[0])
    if fails:
        print("RESULT FAIL (%d)" % len(fails))
        return 1
    print("RESULT PASS%s" % (" (local only; rerun with --live for apex and mirror)" if not a.live else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
