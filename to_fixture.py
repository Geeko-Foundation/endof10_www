# convert_to_fixture.py
import json, sys, pathlib

IN  = pathlib.Path("../endof10/supporter/supporter.json")
OUT = pathlib.Path("../endof10/base/supporter.json")

APP_LABEL = "base"
MODEL_NAME_LOWER = "supporterlink"   # Django model class Supporter -> "supporter"

data = json.load(IN.open("rb"))

# If the JSON is wrapped like {"supporters": [...]}, unwrap it:
if isinstance(data, dict) and len(data) == 1 and isinstance(next(iter(data.values())), list):
    data = next(iter(data.values()))

if not isinstance(data, list):
    raise SystemExit("Expected a list at top-level for a fixture.")

out = []
pk_counter = 1
for item in data:
    # Pass through if it already looks like a fixture row
    if isinstance(item, dict) and {"model","fields"} <= set(item.keys()):
        out.append(item)
        continue

    if not isinstance(item, dict):
        raise SystemExit("Each item must be an object/dict.")

    # Use existing id/pk if present, otherwise auto-increment
    pk = item.pop("pk", item.pop("id", None)) or pk_counter
    pk_counter = max(pk_counter, int(pk) + 1) if isinstance(pk, int) else pk_counter

    out.append({
        "model": f"{APP_LABEL}.{MODEL_NAME_LOWER}",
        "pk": pk,
        "fields": item
    })

OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote fixture: {OUT}")
