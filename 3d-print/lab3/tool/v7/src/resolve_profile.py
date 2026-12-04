"""Flatten a PrusaSlicer vendor preset (with its inherits chain) into one config."""
import re, sys
src, out = sys.argv[1], sys.argv[2]
want = {"printer": "Prusa CORE One HF0.4 nozzle", "print": "0.20mm BALANCED @COREONE HF0.4",
        "filament": "Prusament PLA @COREONE HF0.4"}
sec, cur = {}, None
for line in open(src, encoding="utf-8"):
    line = line.rstrip("\n")
    m = re.match(r"^\[(\w+):(.+)\]$", line)
    if m:
        cur = (m.group(1), m.group(2)); sec[cur] = {}; continue
    if line.startswith("[") or cur is None:
        cur = None if line.startswith("[") else cur; continue
    if "=" in line and not line.startswith("#"):
        k, v = line.split("=", 1); sec[cur][k.strip()] = v.strip()
def resolve(kind, name, depth=0):
    d = sec[(kind, name)]
    res = {}
    for parent in [p.strip() for p in d.get("inherits", "").split(";") if p.strip()]:
        res.update(resolve(kind, parent, depth + 1))
    res.update({k: v for k, v in d.items() if k != "inherits"})
    return res
cfg = {}
for kind, name in want.items():
    r = resolve(kind, name)
    for k in ("compatible_printers", "compatible_printers_condition", "compatible_prints", "compatible_prints_condition", "renamed_from", "alias"):
        r.pop(k, None)
    cfg.update(r)
    cfg[f"{kind}_settings_id"] = name
cfg["perimeters"] = "3"; cfg["support_material"] = "0"; cfg["binary_gcode"] = "0"
cfg["print_settings_id"] = want["print"] + " (3 perimeters)"
with open(out, "w", encoding="utf-8") as f:
    for k in sorted(cfg):
        f.write(f"{k} = {cfg[k]}\n")
print(len(cfg), "keys; bed_shape =", cfg.get("bed_shape"), "; nozzle", cfg.get("nozzle_diameter"), "; perimeters", cfg["perimeters"], "; fill", cfg.get("fill_density"), cfg.get("fill_pattern"))
