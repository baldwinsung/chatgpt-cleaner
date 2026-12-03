# Fake chatgpt.com for screenshots: serves the page dir plus mock
# /api/auth/session and /backend-api/conversations (made-up, neutral titles).
# Usage: python3 mockserver.py <dir>   (listens on 127.0.0.1:8765)
import http.server, json, sys, os
titles = ["Sourdough starter schedule","Regex for ISO dates","Trip packing list",
 "Fix flaky Go test","Weekend hike ideas","Translate menu to Spanish",
 "SQL window functions","Birthday gift ideas"]
items = [{"id":"c%d"%i,"title":t,"update_time":"2026-11-%02dT%02d:15:00Z"%(28-i*2,9+i)} for i,t in enumerate(titles)]
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=sys.argv[1],**k)
    def j(s,o):
        b=json.dumps(o).encode(); s.send_response(200); s.send_header("Content-Type","application/json"); s.end_headers(); s.wfile.write(b)
    def do_GET(s):
        if s.path.startswith("/api/auth/session"): return s.j({"accessToken":"x"})
        if s.path.startswith("/backend-api/conversations"):
            off=int(s.path.split("offset=")[1].split("&")[0]); return s.j({"items":items if off==0 else [],"total":len(items)})
        super().do_GET()
    def log_message(s,*a): pass
http.server.ThreadingHTTPServer(("127.0.0.1",8765),H).serve_forever()
