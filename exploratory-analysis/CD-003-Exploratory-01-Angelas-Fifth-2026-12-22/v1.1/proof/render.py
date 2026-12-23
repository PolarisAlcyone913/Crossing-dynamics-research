"""Build the standalone HTML review copy from the Markdown with Pandoc."""
import pathlib
import re
import subprocess

src = pathlib.Path("Proof-v3.2.2-F1.md").read_text(encoding="utf-8").split("---\n", 2)[-1]
parts = src.split(r"\newpage")
html = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Angela’s Fifth · Proof v3.2.2-F1</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#eef2f6;color:#142942;font:18px/1.5 Georgia,serif}
section{max-width:850px;padding:clamp(16px,5vw,56px);margin:16px auto;background:white}
header,h1,h2,strong,th{font-family:system-ui,sans-serif}
header{font-size:.7em;font-weight:700;color:#00675e;letter-spacing:.06em;border-bottom:1px solid #aec5cb;padding-bottom:10px}
h1,h2{line-height:1.15;color:#49357a;letter-spacing:-.02em}h2{font-size:1.4em}
p{margin:.8em 0}strong{font-size:.94em}
table{width:100%;border-collapse:collapse;font-size:.92em}
td,th{padding:8px;border-bottom:1px solid #d5e0e4;text-align:left}
th{background:#e8f2f1;color:#005e5a}math{font-size:1em}
.scroll{width:100%;overflow-x:auto;padding:6px 0;break-inside:avoid}
math[display=block]{width:max-content;min-width:100%;margin:0;padding:4px 0}
@media(max-width:580px){body{background:white;font-size:17px}section{margin:0}math[display=inline]{max-width:100%;overflow-x:auto}table{font-size:.88em}td,th{padding:5px}math[display=block]{min-width:0;margin:auto}}
@page{size:A4;margin:16mm}
@media print{body{background:white;font-size:10pt;line-height:1.32}section{max-width:none;margin:0;padding:0}section+section{break-before:page}.scroll{overflow:visible}td,th{padding:4px}}
</style></head><body>"""
for i,part in enumerate(parts,1):
    body = subprocess.check_output(["pandoc","-f","markdown","-t","html","--mathml"],input=part,text=True)
    body = re.sub(r'(<math display="block".*?</math>|<table.*?</table>)',r'<div class="scroll">\1</div>',body,flags=re.S)
    html += f"<section><header>ANGELA’S FIFTH　 /　 PROOF v3.2.2-F1　 •　 INTERNAL FREEZE　 {i} / {len(parts)}</header>{body}</section>"
pathlib.Path("Proof-v3.2.2-F1.html").write_text(html+"</body></html>",encoding="utf-8")
