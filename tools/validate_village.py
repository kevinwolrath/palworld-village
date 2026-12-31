"""Validate the engine-neutral village manifest without running Palworld."""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def validate(data):
    errors = []
    if not isinstance(data, dict):
        return ["manifest must be an object"]
    if data.get("schema_version") != 1:
        errors.append("unsupported schema_version")
    if data.get("coordinate_space") != "local_metres":
        errors.append("coordinate_space must be local_metres")
    locations = data.get("locations")
    residents = data.get("residents")
    limits = data.get("limits")
    if not isinstance(locations, list) or not isinstance(residents, list) or not isinstance(limits, dict):
        return errors + ["locations and residents must be arrays; limits must be an object"]
    for key in ("buildings", "residents"):
        if type(limits.get(key)) is not int or limits[key] < 0:
            errors.append(f"invalid limit: {key}")
    ids = set()
    buildings = 0
    for loc in locations:
        if not isinstance(loc, dict):
            errors.append("invalid location")
            continue
        ident = loc.get("id")
        if not isinstance(ident, str) or not ident or ident in ids:
            errors.append(f"invalid or duplicate location ID: {ident}")
        else:
            ids.add(ident)
        if loc.get("kind") not in ("building", "public"):
            errors.append(f"invalid location kind: {ident}")
        buildings += loc.get("kind") == "building"
        for axis in ("x", "y"):
            value = loc.get(axis)
            if type(value) not in (int, float) or not math.isfinite(value):
                errors.append(f"invalid {axis} coordinate: {ident}")
    seen = set()
    for npc in residents:
        if not isinstance(npc, dict):
            errors.append("invalid resident")
            continue
        ident = npc.get("id")
        if not isinstance(ident, str) or not ident or ident in seen:
            errors.append(f"invalid or duplicate resident ID: {ident}")
        else:
            seen.add(ident)
        if not isinstance(npc.get("role"), str) or not npc["role"].strip():
            errors.append(f"missing role: {ident}")
        schedule = npc.get("schedule")
        if not isinstance(schedule, list) or not schedule:
            errors.append(f"missing schedule: {ident}")
            continue
        previous = -1
        for index, event in enumerate(schedule):
            if not isinstance(event, dict):
                errors.append(f"invalid schedule entry: {ident}")
                continue
            hour = event.get("hour")
            if type(hour) is not int or not 0 <= hour < 24 or hour <= previous or (index == 0 and hour != 0):
                errors.append(f"invalid schedule hour: {ident}")
            else:
                previous = hour
            target = event.get("location")
            if not isinstance(target, str) or target not in ids:
                errors.append(f"unknown schedule location: {ident}: {target}")
    for key, actual in (("buildings", buildings), ("residents", len(residents))):
        maximum = limits.get(key)
        if type(maximum) is int and actual > maximum:
            errors.append(f"{key} limit exceeded: {actual} > {maximum}")
    return errors

def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "village" / "manifest.json"
    try:
        errors = validate(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("Village manifest valid.")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
