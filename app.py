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
        elif risk < 55:
            m = f"✅ NTA KIBAZO muri {dist} ({risk:.1f}/100): Ikirere kimeze neza." if is_rw else f"✅ SAFE in {dist} ({risk:.1f}/100): Normal weather."
            box = f'<div class="res safe">{m}</div>'
        elif risk < 80:
            m = f"⚠️ ITANGAZO muri {dist} ({risk:.1f}/100): Ibyago by\'ikirere! Siba imiferege." if is_rw else f"⚠️ WARNING in {dist} ({risk:.1f}/100): Extreme weather risk! Clear drains."
            box = f'<div class="res warn">{m}</div>'
        else:
            m = f"🚨 AKAGA GAKOMEYE muri {dist} ({risk:.1f}/100): Ibyago by\'inkangu n\'imyuzure! Nimuve ahahanamye." if is_rw else f"🚨 HIGH DANGER in {dist} ({risk:.1f}/100): Flood/Landslide threat! Evacuate steep slopes."
            box = f'<div class="res danger">{m}</div>'
            js_msg = json.dumps(m)
        page = HTML.format(
            app_name=APP_NAME, lang="rw" if is_rw else "en", next_lang="en" if is_rw else "rw",
            n_btn="Fungura Iburira" if is_rw else "Enable Alerts", l_btn="English" if is_rw else "Kinyarwanda",
            sub_txt=f"Byakozwe na {CREATOR_NAME} | Iburira ry'Ibiza n'Ubuhinzi" if is_rw else f"Created by {CREATOR_NAME} | Low-Energy Edge AI for Climate & Farming",
            auto_init="Irimo guhuza n'ibyuma bipima..." if is_rw else "Connecting to live district sensors...",
            w_title="⛈️ Isuzuma ry'Ikirere n'Ibiza" if is_rw else "⛈️ 1. AI Weather & Disaster Early Warning",
            d_lbl="Akarere:" if is_rw else "District:", r_lbl="Imvura (mm):" if is_rw else "Rainfall (mm):",
            w_lbl="Umuyaga (km/h):" if is_rw else "Wind (km/h):", m_lbl="Ubuhehere (%):" if is_rw else "Soil Wetness (%):",
            t_lbl="Ubushyuhe (°C):" if is_rw else "Temp (°C):", s_lbl="Umuhanamo (deg):" if is_rw else "Hill Slope (deg):",
            go_btn="Suzuma Ibiza" if is_rw else "Run AI Risk Prediction",
            c_title="🌱 Isuzuma ry'Ibihingwa" if is_rw else "🌱 2. Offline Crop Leaf Doctor",
            c_desc="Shyiraho ifoto y'ikibabi:" if is_rw else "Upload a leaf photo to scan green chlorophyll vs. yellow stress:",
            rain=rain, wind=wind, moisture=moist, temp=temp, slope=slope, alert_box=box, js_msg=js_msg
        )
        self.send_response(200); self.send_header("Content-type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(page.encode("utf-8"))

PORT = int(os.environ.get("PORT", 8000))
with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"Running {APP_NAME} on port {PORT}")
    httpd.serve_forever()
