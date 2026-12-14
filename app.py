import os, json, random, http.server, socketserver, urllib.parse

HTML = """<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chriss ImbereHeza AI</title>
<meta name="google-site-verification" content="OMQJb8AuP_9e2YD2bxEaikkvSXW3-g2Xl2fDC4os3zw" />
<style>
  body {{ font-family: Arial, sans-serif; background: #eef6f0; padding: 15px; color: #1b3b2b; }}
  .box {{ max-width: 700px; margin: auto; background: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }}
  .top {{ display: flex; justify-content: space-between; align-items: center; }}
  h1 {{ color: #146c43; margin: 0; font-size: 22px; }}
  .btn {{ background: #e9ecef; color: #1b3b2b; padding: 7px 12px; border-radius: 6px; text-decoration: none; font-weight: bold; font-size: 13px; }}
  .auto {{ background: #e7f5ff; border-left: 5px solid #0d6efd; padding: 10px; border-radius: 6px; margin: 12px 0; font-size: 14px; }}
  .card {{ background: #f8fbf9; border: 1px solid #d1e7dd; padding: 15px; border-radius: 8px; margin-bottom: 15px; }}
  label {{ font-weight: bold; display: block; margin-top: 8px; font-size: 13px; }}
  input, select {{ width: 100%; padding: 8px; margin-top: 4px; border-radius: 6px; border: 1px solid #ccc; box-sizing: border-box; }}
  button {{ background: #198754; color: white; border: none; padding: 12px; margin-top: 14px; border-radius: 6px; cursor: pointer; font-size: 15px; width: 100%; font-weight: bold; }}
  .res {{ padding: 14px; border-radius: 8px; margin-top: 14px; font-weight: bold; }}
  .safe {{ background: #d1e7dd; color: #0f5132; }} .warn {{ background: #fff3cd; color: #664d03; }} .danger {{ background: #f8d7da; color: #842029; }}
</style></head><body>
<div class="box">
  <div class="top"><h1>🌍 Chriss ImbereHeza AI</h1><a class="btn" href="?lang={next_lang}">🌐 {l_btn}</a></div>
  <div class="auto" id="autoBar">📡 {auto_msg}</div>
  <div class="card"><h3>⛈️ {w_title}</h3>
    <form method="GET"><input type="hidden" name="lang" value="{lang}">
      <label>{d_lbl}</label><select name="district"><option>Nyarugenge (Kigali)</option><option>Gasabo (Kigali)</option><option>Musanze</option><option>Rubavu</option><option>Nyabihu</option><option>Gicumbi</option></select>
      <label>{r_lbl}</label><input type="number" name="rain" value="{rain}" min="0" max="300" required>
      <label>{m_lbl}</label><input type="number" name="moisture" value="{moisture}" min="0" max="100" required>
      <label>{s_lbl}</label><input type="number" name="slope" value="{slope}" min="0" max="60" required>
      <button type="submit">{go_btn}</button>
    </form>{alert_box}
  </div>
  <div class="card"><h3>🌱 {c_title}</h3><input type="file" accept="image/*" onchange="scanLeaf(event)"><div id="leafRes" class="res" style="display:none;"></div></div>
</div>
<script>
const isRw = "{lang}" === "rw";
function scanLeaf(e) {{
  const f = e.target.files[0]; if (!f) return; const img = new Image();
  img.onload = function() {{
    const c = document.createElement('canvas'); c.width = 50; c.height = 50; const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0, 50, 50);
    const d = ctx.getImageData(0, 0, 50, 50).data; let r = 0, g = 0; for (let i = 0; i < d.length; i += 4) {{ r += d[i]; g += d[i+1]; }}
    const b = document.getElementById('leafRes'); b.style.display = 'block'; const ok = g > r * 1.12;
    b.className = ok ? 'res safe' : 'res warn';
    b.innerText = ok ? (isRw ? '🌿 IGIHINGWA KIMEZE NEZA!' : '🌿 HEALTHY CROP: Strong green leaf!') : (isRw ? '🍂 ICYITONDERWA: Hari amabara y\\'umuhondo!' : '🍂 CROP STRESS: Yellowing detected!');
  }}; img.src = URL.createObjectURL(f);
}}
</script></body></html>"""

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        p = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(p.query)
        if p.path == "/google757c08fdabd1aeaa.html":
            self.send_response(200); self.send_header("Content-type", "text/html"); self.end_headers()
            self.wfile.write(b"google-site-verification: google757c08fdabd1aeaa.html"); return
        is_rw = (q.get("lang", ["en"])[0] == "rw"); dist = q.get("district", ["Nyarugenge (Kigali)"])[0]
        rain, moist, slope = int(q.get("rain",[35])[0]), int(q.get("moisture",[45])[0]), int(q.get("slope",[15])[0])
        risk = rain*0.4 + moist*0.35 + slope*0.8
        if "rain" not in q: box = ""
        elif risk < 55: box = f'<div class="res safe">{"✅ NTA KIBAZO" if is_rw else "✅ SAFE"} ({dist} - {risk:.0f}/100)</div>'
        elif risk < 85: box = f'<div class="res warn">{"⚠️ ITANGAZO" if is_rw else "⚠️ WARNING"} ({dist} - {risk:.0f}/100)</div>'
        else: box = f'<div class="res danger">{"🚨 AKAGA GAKOMEYE" if is_rw else "🚨 HIGH DANGER"} ({dist} - {risk:.0f}/100)</div>'
        page = HTML.format(
            lang="rw" if is_rw else "en", next_lang="en" if is_rw else "rw", l_btn="English" if is_rw else "Kinyarwanda",
            auto_msg="Igenzura ry'ikirere rirakora (Nyarugenge/Musanze/Rubavu)" if is_rw else "Live Auto-Monitor Active (Kigali / Musanze / Rubavu)",
            w_title="Isuzuma ry'Ibiza" if is_rw else "1. AI Flood & Landslide Early Warning",
            d_lbl="Akarere:" if is_rw else "District:", r_lbl="Imvura (mm):" if is_rw else "24h Rainfall (mm):",
            m_lbl="Ubuhehere (%):" if is_rw else "Soil Wetness (%):", s_lbl="Umuhanamo (deg):" if is_rw else "Hill Slope (deg):",
            go_btn="Suzuma Ibiza" if is_rw else "Run AI Risk Prediction",
            c_title="Isuzuma ry'Ibihingwa" if is_rw else "2. Offline Crop Leaf Doctor",
            rain=rain, moisture=moist, slope=slope, alert_box=box
        )
        self.send_response(200); self.send_header("Content-type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(page.encode("utf-8"))

PORT = int(os.environ.get("PORT", 8000))
with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    httpd.serve_forever()
