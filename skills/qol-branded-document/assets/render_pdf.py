#!/usr/bin/env python3
"""
Render a QOL-branded HTML document to a polished PDF.

Two-pass Chrome DevTools Protocol render:
  - page 1 (title page) is printed WITHOUT a footer
  - pages 2..N get a footer: solid black top rule, black thin text,
    left label / centered page number / right label
  - the two PDFs are merged with `pdfunite` (poppler)

Why CDP instead of `--print-to-pdf`: the plain flag can't place a footer in
the page margin, so footers end up overlapping content. CDP's printToPDF
`footerTemplate` lives in a real margin that reserves space, so nothing
collides and every page (except the title) is numbered.

Usage:
  python3 render_pdf.py INPUT.html OUTPUT.pdf ["FOOTER LEFT"] ["FOOTER RIGHT"]

Requires: Google Chrome, the `websocket-client` python package, and `pdfunite`.
Tune MARGINS below if you want more/less whitespace.
"""
import json, subprocess, time, urllib.request, base64, os, signal, tempfile, sys, html
from urllib.request import pathname2url
import websocket  # pip install websocket-client

if len(sys.argv) < 3:
    sys.exit("usage: render_pdf.py INPUT.html OUTPUT.pdf [FOOTER_LEFT] [FOOTER_RIGHT]")

HTML_IN   = os.path.abspath(sys.argv[1])
OUT       = os.path.abspath(sys.argv[2])
FOOT_LEFT = sys.argv[3] if len(sys.argv) > 3 else "QUIET OPERATORS LAB · CONFIDENTIAL"
FOOT_RIGHT= sys.argv[4] if len(sys.argv) > 4 else ""

CHROME = os.environ.get("CHROME_BIN",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
PORT = int(os.environ.get("CDP_PORT", "9333"))
FILE_URL = "file://" + pathname2url(HTML_IN)
TITLE_PDF, BODY_PDF = "/tmp/qol_title.pdf", "/tmp/qol_body.pdf"
UDD = tempfile.mkdtemp(prefix="cdp-")

# generous margins (inches). top/left/right roomy; bottom holds the footer.
MARGINS = dict(marginTop=1.0, marginBottom=1.1, marginLeft=1.05, marginRight=1.05)
PAPER   = dict(paperWidth=8.27, paperHeight=11.69, printBackground=True, preferCSSPageSize=False)

FOOTER = (
  '<div style="width:100%;box-sizing:border-box;padding:0 27mm 10mm;'
  'font-family:-apple-system,Helvetica,Arial,sans-serif;font-size:7.5pt;'
  'color:#000;font-weight:300;letter-spacing:.05em;">'
  '<div style="border-top:0.6px solid #000;padding-top:6px;display:flex;align-items:baseline;">'
  f'<span style="flex:1;text-align:left;">{html.escape(FOOT_LEFT)}</span>'
  '<span style="flex:0 0 auto;"><span class="pageNumber"></span></span>'
  f'<span style="flex:1;text-align:right;">{html.escape(FOOT_RIGHT)}</span>'
  '</div></div>'
)

proc = subprocess.Popen(
  [CHROME, "--headless=new", "--disable-gpu", "--no-first-run",
   "--no-default-browser-check", f"--remote-debugging-port={PORT}",
   "--remote-allow-origins=*", f"--user-data-dir={UDD}", FILE_URL],
  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def get_ws():
  for _ in range(60):
    try:
      for t in json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json")):
        if t.get("type") == "page" and os.path.basename(HTML_IN) in t.get("url", ""):
          return t["webSocketDebuggerUrl"]
    except Exception:
      pass
    time.sleep(0.25)
  raise RuntimeError("no page target")

try:
  ws = websocket.create_connection(get_ws(), max_size=None)
  _id = 0
  def send(method, params=None):
    global _id; _id += 1
    ws.send(json.dumps({"id": _id, "method": method, "params": params or {}}))
    return _id
  def wait(target_id=None, event=None):
    while True:
      m = json.loads(ws.recv())
      if target_id and m.get("id") == target_id: return m
      if event and m.get("method") == event: return m

  send("Page.enable")
  nid = send("Page.navigate", {"url": FILE_URL})
  wait(target_id=nid); wait(event="Page.loadEventFired")
  time.sleep(2.6)  # let the Pretendard webfont settle

  def print_pdf(path, ranges, footer):
    p = dict(PAPER); p.update(MARGINS); p["pageRanges"] = ranges
    if footer:
      p.update(displayHeaderFooter=True, headerTemplate="<div></div>", footerTemplate=FOOTER)
    else:
      p["displayHeaderFooter"] = False
    pid = send("Page.printToPDF", p)
    with open(path, "wb") as f:
      f.write(base64.b64decode(wait(target_id=pid)["result"]["data"]))

  print_pdf(TITLE_PDF, "1", footer=False)
  print_pdf(BODY_PDF, "2-", footer=True)
  ws.close()
finally:
  proc.send_signal(signal.SIGTERM)
  try: proc.wait(timeout=5)
  except Exception: proc.kill()

subprocess.run(["pdfunite", TITLE_PDF, BODY_PDF, OUT], check=True)
print("OK", os.path.getsize(OUT), "bytes ->", OUT)
