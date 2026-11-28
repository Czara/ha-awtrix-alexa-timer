"""Generate localized Home Assistant blueprints (Python standard library only)."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true", help="Fail if generated files differ")
args = parser.parse_args()
template = (ROOT / "src/blueprint.template.yaml").read_text(encoding="utf-8")
pattern = re.compile(r"@@([\w.]+)@@")
keys = set(pattern.findall(template))
for path in sorted((ROOT / "translations").glob("*.json")):
    translations = json.loads(path.read_text(encoding="utf-8"))
    if set(translations) != keys:
        raise ValueError(f"{path.name}: missing {keys-set(translations)}, extra {set(translations)-keys}")
    result = pattern.sub(lambda m: translations[m[1]], template)
    target = ROOT / "blueprints" / f"alexa_timer_{path.stem}.yaml"
    if args.check:
        if not target.exists() or target.read_text(encoding="utf-8") != result:
            raise SystemExit(f"Out of date: {target}")
    else:
        target.parent.mkdir(exist_ok=True)
        target.write_text(result, encoding="utf-8")
    print(target.name)
