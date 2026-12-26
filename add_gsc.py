from pathlib import Path
import re

token = "bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4"
tag = f'<meta name="google-site-verification" content="{token}" />'
files = list(Path("dist").rglob("*.html"))
updated = 0
for p in files:
    s = p.read_text(encoding="utf-8")
    if token in s:
        continue
    if re.search(r"<head\b[^>]*>", s, re.I):
        s = re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + "\n" + tag, s, count=1, flags=re.I)
        p.write_text(s, encoding="utf-8")
        updated += 1
print("HTML FILES:", len(files))
print("GSC TAG INSERTED:", updated)
print("MISSING HEAD:", sum(not re.search(r"<head\b[^>]*>", p.read_text(encoding="utf-8"), re.I) for p in files))
