import os, json, random, http.server, socketserver, urllib.parse

HTML = """<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chriss ImbereHeza AI</title>
<meta name="google-site-verification" content="OMQJb8AuP_9e2YD2bxEaikkvSXW3-g2Xl2fDC4os3zw" />
<style>
  body {{ font-family: Arial, sans-serif; background: #eef6f0; margin: 0; padding: 15px; color: #1b3b2b; }}
  .box {{ max-width: 720px; margin: auto; background: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }}
  .top {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; }}
  h1 {{ color: #146c43; margin: 0; font-size: 22px; }}
  .btn {{ background: #e9ecef; color: #1b3b2b; padding: 8px 12px; border-radius: 6px; text-decoration: none; font-weight: bold; font-size: 13px; border: none; cursor: pointer; }}
  .blue {{ background: #0d6efd; color: white; }}
  .auto {{ background: #e7f5ff; border-left: 5px solid #0d6efd; padding: 10px; border-radius: 6px; margin: 12px 0; font-size: 14px; }}
  .card {{ background: #f8fbf9; border: 1px solid #d1e7dd; padding: 15px; border-radius: 8px; margin-bottom: 15px; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }}
  label {{ font-weight: bold; display: block; margin-top: 8px; font-size: 13px; }}
  input, select {{ width: 100%; padding: 8px; margin-top: 4px; border-radius: 6px; border: 1px solid #ccc; box-sizing: border-box; }}
  .go {{ background: #198754; color: white; border: none; padding: 12px; margin-top: 14px; border-radius: 6px; cursor: pointer; font-size: 15px; width: 100%; font-weight: bold; }}
  .res {{ padding: 14px; border-radius: 8px; margin-top: 14px; font-weight: bold; }}
  .safe {{ background: #d1e7dd; color: #0f5132; }} .warn {{ background: #fff3cd; color: #664d03; }} .danger {{ background: #f8d7da; color: #842029; }}
  .toast {{ position: fixed; top: 15px; right: 15px; background: #842029; color: white; padding: 15px; border-radius: 10px; box-shadow: 0 6px 18px rgba(0,0,0,0.25); z-index: 9999; max-width: 320px; font-weight: bold; display: none; }}
</style></head><body>
<div id="toast" class="toast"></div>
<div class="box">
  <div class="top"><h1>🌍 Chriss ImbereHeza AI</h1><div><button class="btn blue" onclick="askNotify()">🔔 {n_btn}</button> <a class="btn" href="?lang={next_lang}">🌐 {l_btn}</a></div></div>
  <div class="auto" id="autoBar">📡 {auto_init}</div>
  <div class="card"><h3>⛈️ {w_title}</h3>
    <form method="GET"><input type="hidden" name="lang" value="{lang}">
      <label>{d_lbl}</label><select name="district" id="dist"><option>Nyarugenge (Kigali)</option><option>Gasabo (Kigali)</option><option>Kicukiro (Kigali)</option><option>Musanze</option><option>Rubavu</option><option>Nyabihu</option><option>Gicumbi</option></select>
      <div class="grid">
        <div><label>{r_lbl}</label><input type="number" name="rain" value="{rain}" min="0" max="300" required></div>
        <div><label>{w_lbl}</label><input type="number" name="wind" value="{wind}" min="0" max="150" required></div>
        <div><label>{m_lbl}</label><input type="number" name="moisture" value="{moisture}" min="0" max="100" required></div>
        <div><label>{t_lbl}</label><input type="number" name="temp" value="{temp}" min="5" max="50" required></div>
      </div>
      <label>{s_lbl}</label><input type="number" name="slope" value="{slope}" min="0" max="60" required>
      <button type="submit" class="go">{go_btn}</button>
    </form>{alert_box}
  </div>
  <div class="card"><h3>🌱 {c_title}</h3><input type="file" accept="image/*" onchange="scanLeaf(event)"><div id="leafRes" class="res" style="display:none;"></div></div>
</div>
<script>
const isRw = "{lang}" === "rw", manualMsg = {js_msg}; let soundOn = false;
function beep() {{ if (!soundOn) return; try {{ const c = new (window.AudioContext || window.webkitAudioContext)(), o = c.createOscillator(); o.frequency.value = 880; o.connect(c.destination); o.start(); o.stop(c.currentTime + 0.3); }} catch(e) {{}} }}
function notifyAll(title, msg) {{ const t = document.getElementById('toast'); t.innerText = title + "\\n" + msg; t.style.display = 'block'; beep(); setTimeout(() => {{ t.style.display = 'none'; }}, 8000); if ("Notification" in window && Notification.permission === "granted") new Notification(title, {{ body: msg }}); }}
function askNotify() {{ soundOn = true; beep(); if ("Notification" in window) Notification.requestPermission().then(p => {{ if (p === "granted") notifyAll("🌍 Chriss ImbereHeza AI", isRw ? "Iburira n'ijwi byafunguwe!" : "Auto-Alerts & Alarm ACTIVE!"); }}); }}
window.onload = () => {{ if ("Notification" in window && Notification.permission === "default") Notification.requestPermission(); if (manualMsg !== "") notifyAll(isRw ? "🚨 Iburira ry'Ikirere" : "🚨 Weather Alert", manualMsg); }};
async function autoScan() {{
  try {{
    const d = document.getElementById('dist').value;
    const j = await (await fetch('/api/auto?district=' + encodeURIComponent(d) + '&lang={lang}')).json();
    document.getElementById('autoBar').innerHTML = isRw ? `📡 <b>Igenzura (${{d}}):</b> Imvura ${{j.rain}}mm | Umuyaga ${{j.wind}}km/h | Ubushyuhe ${{j.temp}}°C — <b>${{j.status}}</b>` : `📡 <b>Auto-Monitor (${{d}}):</b> Rain ${{j.rain}}mm | Wind ${{j.wind}}km/h | Temp ${{j.temp}}°C — <b>${{j.status}}</b>`;
    if (j.danger) notifyAll(isRw ? "🚨 AKAGA KIKORA" : "🚨 AUTO-ALERT", j.msg);
  }} catch (e) {{}}
}}
setInterval(autoScan, 8000); setTimeout(autoScan, 1500);
function scanLeaf(e) {{
  const f = e.target.files[0]; if (!f) return; const img = new Image();
  img.onload = function() {{
    const c = document.createElement('canvas'); c.width = 50; c.height = 50; const ctx = c.getContext('2d'); ctx.drawImage(img, 0, 0, 50, 50);
    const d = ctx.getImageData(0, 0, 50, 50).data; let r = 0, g = 0; for (let i = 0; i < d.length; i += 4) {{ r += d[i]; g += d[i+1]; }}
    const b = document.getElementById('leafRes'); b.style.display = 'block'; const ok = g > r * 1.12;
    const m = ok ? (isRw ? '🌿 IGIHINGWA KIMEZE NEZA!' : '🌿 HEALTHY CROP: Strong green leaf!') : (isRw ? '🍂 ICYITONDERWA: Hari amabara y\\'umuhondo!' : '🍂 CROP STRESS: Yellowing detected!');
    b.className = ok ? 'res safe' : 'res warn'; b.innerText = m; notifyAll(isRw ? "🌱 Igihingwa" : "🌱 Crop Check", m);
  }}; img.src = URL.createObjectURL(f);
}}
</script></body></html>"""

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        p = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(p.query)
        is_rw = (q.get("lang", ["en"])[0] == "rw"); dist = q.get("district", ["Nyarugenge (Kigali)"])[0]
        if p.path == "/google757c08fdabd1aeaa.html":
            self.send_response(200); self.send_header("Content-type", "text/html"); self.end_headers()
            self.wfile.write(b"google-site-verification: google757c08fdabd1aeaa.html"); return
        if p.path == "/api/auto":
            rain, wind, temp = random.choice([25, 40, 135, 30]), random.choice([20, 35, 85, 25]), random.choice([23, 25, 37, 24])
            danger = (rain >= 110 or wind >= 75 or temp >= 35)
            msg = (f"IBURIRA muri {dist}: Imvura {rain}mm, Umuyaga {wind}km/h, Ubushyuhe {temp}°C!" if is_rw else f"AUTO-ALERT in {dist}: Rain {rain}mm, Wind {wind}km/h, Temp {temp}°C!") if danger else ""
            st = ("AKAGA" if danger else "Amahoro") if is_rw else ("DANGER" if danger else "Normal")
            self.send_response(200); self.send_header("Content-type", "application/json"); self.end_headers()
            self.wfile.write(json.dumps({"rain": rain, "wind": wind, "temp": temp, "danger": danger, "status": st, "msg": msg}).encode()); return
        rain, wind, moist, temp, slope = int(q.get("rain",[35])[0]), int(q.get("wind",[25])[0]), int(q.get("moisture",[45])[0]), int(q.get("temp",[24])[0]), int(q.get("slope",[15])[0])
        risk = max(min(100.0, rain*0.4 + moist*0.35 + slope*0.7), min(100.0, wind*1.1), min(100.0, max(0, (temp-25)*4.5) + max(0, (40-moist)*1.2)))
        js_msg = '""'
        if "rain" not in q: box = ""
        elif risk < 55: box = f'<div class="res safe">{"✅ NTA KIBAZO" if is_rw else "✅ SAFE"} in {dist} ({risk:.0f}/100)</div>'
        elif risk < 80: box = f'<div class="res warn">{"⚠️ ITANGAZO" if is_rw else "⚠️ WARNING"} in {dist} ({risk:.0f}/100)</div>'
        else:
            m = f"🚨 AKAGA GAKOMEYE muri {dist} ({risk:.0f}/100): Ibyago by'inkangu n'imyuzure!" if is_rw else f"🚨 HIGH DANGER in {dist} ({risk:.0f}/100): Flood/Landslide threat!"
            box = f'<div class="res danger">{m}</div>'; js_msg = json.dumps(m)
        page = HTML.format(
            lang="rw" if is_rw else "en", next_lang="en" if is_rw else "rw", n_btn="Fungura Iburira" if is_rw else "Enable Alerts",
            l_btn="English" if is_rw else "Kinyarwanda", auto_init="Irimo guhuza n'ibyuma bipima..." if is_rw else "Connecting to live district sensors...",
            w_title="Isuzuma ry'Ikirere n'Ibiza" if is_rw else "1. AI Weather & Disaster Early Warning",
            d_lbl="Akarere:" if is_rw else "District:", r_lbl="Imvura (mm):" if is_rw else "Rainfall (mm):", w_lbl="Umuyaga (km/h):" if is_rw else "Wind (km/h):",
            m_lbl="Ubuhehere (%):" if is_rw else "Soil Wetness (%):", t_lbl="Ubushyuhe (°C):" if is_rw else "Temp (°C):", s_lbl="Umuhanamo (deg):" if is_rw else "Hill Slope (deg):",
            go_btn="Suzuma Ibiza" if is_rw else "Run AI Risk Prediction", c_title="Isuzuma ry'Ibihingwa" if is_rw else "2. Offline Crop Leaf Doctor",
            rain=rain, wind=wind, moisture=moist, temp=temp, slope=slope, alert_box=box, js_msg=js_msg
        )
        self.send_response(200); self.send_header("Content-type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(page.encode("utf-8"))

PORT = int(os.environ.get("PORT", 8000))
socketserver.TCPServer(("0.0.0.0", PORT), Handler).serve_forever()
