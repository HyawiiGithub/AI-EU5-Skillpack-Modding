# Count Verification

Patch: EU5 1.4.10 (build 27086590).

## Sources

- Page headline: the EU5 Wiki page states the count in its title or summary.
- Rows data: each surface has a `rows.json` feed, for example `https://eu5wiki.org/triggers/rows.json`.
- Detail pages: use these to confirm a single trigger, effect, scope, on_action, or event target.
- Page footer: states the game version and build number.

## Method

1. Open the page and record the headline count.
2. Fetch the `rows.json` feed and count the rows.
3. Compare the two numbers.
4. For on_actions, decode the expected scope and fired-from-code fields.
5. Record the build number from the page footer.
6. If the numbers differ, state the difference and do not pick one silently.

## On_action rows decoding

The 1.4.10 `on-actions/rows.json` feed has this shape:

```json
{
  "cols": [
    {"key": "expected-scope", "dict": ["none/any", "Country", "Exploration", "Location"]},
    {"key": "fired-from-code", "dict": ["No", "Yes"]}
  ],
  "rows": [
    ["Monthly country pulse", "monthly_country_pulse", 0, [1, 1], [1, 0]]
  ]
}
```

For each row:

- `row[3][0]` is the expected scope index in `cols[0].dict`.
- `row[4][1]` is the fired-from-code index in the order `["Yes", "No"]`, where `0` is Yes and `1` is No.
- A row with `-1` in the scope or fired fields is a documentation row and is not a playable on_action.

The 1.4.10 data gives:

- 256 rows total.
- 1 documentation row.
- 255 playable on_actions.
- 177 fired from code.
- 78 not fired from code.
- 174 expected scope `none/any`.
- 77 expected scope `Country`.
- 3 expected scope `Location`.
- 1 expected scope `Exploration`.

## Count tool

Run:

```text
python3 tools/count_surfaces.py
```

The tool fetches the rows data for each surface, prints the counts, and compares them with the 1.4.10 baseline. It requires network access. If the wiki changes its feed format, update the parser.

GitHub Actions runs this tool on pushes and pull requests through `.github/workflows/count-surfaces.yml`. The workflow fails when a count line shows `DIFF`.

## What to do if a count differs

- Check the page footer for the build number.
- Check whether the page has been updated to the new patch.
- Check whether the rows feed includes a documentation row.
- Check whether a new surface was added or a surface was removed.
- Update the baseline and every Orientation line.
- State the old count, the new count, and the source.
- Do not silently change a count.

## Orientation

v1.4.10 has 1,968 triggers, 1,662 effects, 143 scopes, 256 on_actions (177 fired from code), 308 event targets, 1,077 scripted triggers, 1,296 script values, 484 custom localization keys, 586 scripted effects, and 73 define groups. Confirm against script_docs for the target patch.
