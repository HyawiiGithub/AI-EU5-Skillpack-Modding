#!/usr/bin/env python3
"""Count EU5 Wiki scripting surfaces for the target patch.

Usage:
    python3 tools/count_surfaces.py

The script fetches the public rows.json feeds from eu5wiki.org, prints the
counts, and compares them with the 1.4.10 baseline in this pack.

Notes:
- The wiki can change its feed format. If a fetch or parse fails, open the
  page headline and the rows feed manually and update this script.
- The on_action rows feed uses a mixed index order. The expected scope index
  uses cols[0].dict order. The fired-from-code index uses ["Yes", "No"] order.
  This was verified against the 1.4.10 data.
- The script requires network access.
"""

import json
import sys
import urllib.request

USER_AGENT = "Mozilla/5.0 (compatible; EU5SkillPack/1.0)"
BASE = "https://eu5wiki.org"

SURFACES = {
    "triggers": "/triggers/rows.json",
    "effects": "/effects/rows.json",
    "scopes": "/scopes/rows.json",
    "on_actions": "/on-actions/rows.json",
    "event_targets": "/event-targets/rows.json",
    "scripted_triggers": "/scripted-triggers/rows.json",
    "script_values": "/script-values/rows.json",
    "custom_localization": "/custom-localization/rows.json",
    "scripted_effects": "/scripted-effects/rows.json",
    "defines": "/defines/rows.json",
}

BASELINE_1_4_10 = {
    "triggers": 1968,
    "effects": 1662,
    "scopes": 143,
    "on_actions": 256,
    "on_actions_fired_from_code": 177,
    "event_targets": 308,
    "scripted_triggers": 1077,
    "script_values": 1296,
    "custom_localization": 484,
    "scripted_effects": 586,
    "defines": 73,
}


def fetch_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def count_rows(url):
    data = fetch_json(url)
    rows = data.get("rows", [])
    return len(rows)


def count_on_actions(url):
    data = fetch_json(url)
    rows = data.get("rows", [])
    cols = data.get("cols", [])
    scope_dict = cols[0].get("dict", []) if cols else []
    fired_order = ["Yes", "No"]

    playable = 0
    fired_yes = 0
    fired_no = 0
    scopes = {}

    for row in rows:
        if len(row) < 5:
            continue
        scope_pair = row[3]
        fired_pair = row[4]
        if not scope_pair or not fired_pair:
            continue
        scope_index = scope_pair[0]
        fired_index = fired_pair[1] if len(fired_pair) > 1 else -1
        if scope_index < 0:
            continue
        playable += 1
        scope_name = scope_dict[scope_index] if scope_index < len(scope_dict) else "unknown"
        scopes[scope_name] = scopes.get(scope_name, 0) + 1
        if fired_index == 0:
            fired_yes += 1
        elif fired_index == 1:
            fired_no += 1

    return {
        "rows": len(rows),
        "playable": playable,
        "fired_yes": fired_yes,
        "fired_no": fired_no,
        "scopes": scopes,
    }


def main():
    print("EU5 Wiki surface counts")
    print("Baseline: 1.4.10 (build 27086590)")
    print()

    results = {}
    failures = []

    for name, path in SURFACES.items():
        url = BASE + path
        try:
            if name == "on_actions":
                result = count_on_actions(url)
                results[name] = result["rows"]
                print(f"{name}: {result['rows']} rows")
                print(f"  playable: {result['playable']}")
                print(f"  fired from code: {result['fired_yes']}")
                print(f"  not fired from code: {result['fired_no']}")
                for scope_name in sorted(result["scopes"]):
                    print(f"  expected scope {scope_name}: {result['scopes'][scope_name]}")
                print(f"  baseline fired from code: {BASELINE_1_4_10['on_actions_fired_from_code']}")
            else:
                count = count_rows(url)
                results[name] = count
                print(f"{name}: {count}")
                print(f"  baseline: {BASELINE_1_4_10[name]}")
        except Exception as exc:
            failures.append((name, url, repr(exc)))
            print(f"{name}: ERROR {exc!r}")

    print()
    print("Comparison with 1.4.10 baseline")
    for name, count in results.items():
        expected = BASELINE_1_4_10.get(name)
        if expected is None:
            continue
        status = "PASS" if count == expected else "DIFF"
        print(f"{name}: {count} vs {expected} -> {status}")

    if failures:
        print()
        print("Failures")
        for name, url, error in failures:
            print(f"{name}: {url} -> {error}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
