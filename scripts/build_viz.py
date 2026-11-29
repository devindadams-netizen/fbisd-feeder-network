"""Build the feeder-network page from viz/feeder_network.src.html and the verified dataset.

Writes:
  viz/fbisd_feeder_network.html  standalone page (open it directly in a browser)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "viz" / "feeder_network.src.html").read_text(encoding="utf-8")
data = json.loads((ROOT / "data" / "fbisd_feeder_2026_27.json").read_text(encoding="utf-8"))
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
body = src.replace("__DATA__", payload)

page = (
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    "</head>\n<body>\n" + body + "\n</body>\n</html>\n"
)
(ROOT / "viz" / "fbisd_feeder_network.html").write_text(page, encoding="utf-8")
print("wrote viz/fbisd_feeder_network.html")
