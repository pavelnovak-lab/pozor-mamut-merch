#!/usr/bin/env python3
# Sestaví index.html z template.html: vloží logo a záložní snímek publikovaných CSV.
import base64, datetime, json, re, urllib.request
from pathlib import Path

here = Path(__file__).parent
t = (here / "template.html").read_text(encoding="utf8")
urls = dict(re.findall(r'^\s*(prodeje|cis):"([^"]+)"', t, re.M))
snap = {k: urllib.request.urlopen(u).read().decode("utf8") for k, u in urls.items()}
snap["at"] = datetime.datetime.now().strftime("%-d. %-m. %Y %H:%M")
logo = base64.b64encode((here / "logo-piskove.svg").read_bytes()).decode()
t = t.replace("__LOGO__", "data:image/svg+xml;base64," + logo)
t = t.replace("__LOGOSVG__", (here / "logo-trojuhelnik.svg").read_text(encoding="utf8"))  # stejné logo jako web koncertů
t = t.replace("__SNAP__", json.dumps(snap, ensure_ascii=False).replace("</", "<\\/"))
(here / "index.html").write_text(t, encoding="utf8")
