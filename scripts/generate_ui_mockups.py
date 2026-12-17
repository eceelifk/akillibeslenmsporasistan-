"""
NEXUS FIT — 6 Gerçekçi Ticari Ürün Ekranı (Whoop / Hevy Pro Matte Tasarım Sistemi)
Palet: Saf Mat Karbon (#0B0B0D), Mat Füme Kartlar (#151519), İnce Çizgi (#26262E), Atletik Volt (#C6F135)
Sıfır emoji, sıfır neon parlama/gradyan, sıfır geliştirici jargonu — %100 satılabilir ürün arayüzü.
"""

import os
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DIR = os.path.abspath("design/mockups")
HTML_DIR = os.path.abspath("design/mockups_html")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)

# Lucide-style 1.8px crisp vector SVG icons
ICONS = {
    "home": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/></svg>',
    "dumbbell": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 6.5h11"/><path d="M6.5 17.5h11"/><path d="M3 10v4"/><path d="M21 10v4"/><path d="M6.5 6.5v11"/><path d="M17.5 6.5v11"/><path d="M3 12h3.5"/><path d="M17.5 12H21"/></svg>',
    "chef": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/></svg>',
    "bag": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>',
    "pill": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z"/><path d="m8.5 8.5 7 7"/></svg>',
    "user": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M20 21a8 8 0 1 0-16 0"/></svg>',
    "flame": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/></svg>',
    "droplet": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"/></svg>',
    "plus": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
    "mic": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/></svg>',
    "shield": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "arrow": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>',
    "swap": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 3 4 4-4 4"/><path d="M20 7H4"/><path d="m8 21-4-4 4-4"/><path d="M4 17h16"/></svg>',
    "search": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>',
    "check": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
    "bell": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>',
    "trend": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>',
    "clock": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "x": '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>',
    "sliders": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/><line x1="1" y1="14" x2="7" y2="14"/><line x1="9" y1="8" x2="15" y2="8"/><line x1="17" y1="16" x2="23" y2="16"/></svg>',
    "moon": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>',
    "sun": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>',
}

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1440px; height: 900px; overflow: hidden;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  background: #0B0B0D; color: #F4F4F5;
  font-feature-settings: "cv02", "cv03", "cv04", "cv11";
  display: flex;
}
.tnum { font-variant-numeric: tabular-nums; }

/* Sidebar */
.sidebar {
  width: 244px; background: #111114;
  border-right: 1px solid #24242B;
  padding: 26px 16px; display: flex; flex-direction: column; flex-shrink: 0;
}
.brand { display: flex; align-items: center; gap: 11px; padding: 0 8px 26px; }
.logo-mark {
  width: 34px; height: 34px; border-radius: 9px;
  background: #C6F135; color: #0B0B0D;
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-size: 16px; letter-spacing: -0.5px;
}
.brand-txt { font-size: 15.5px; font-weight: 800; letter-spacing: -0.3px; color: #FAFAFA; }
.brand-sub { font-size: 11px; color: #71717A; font-weight: 500; }

.nav-sec {
  font-size: 10.5px; font-weight: 600; color: #52525B;
  text-transform: uppercase; letter-spacing: 0.9px; padding: 10px 10px 7px;
}
.nav-item {
  display: flex; align-items: center; gap: 11px;
  padding: 10px 12px; border-radius: 10px; margin-bottom: 3px;
  font-size: 13.5px; font-weight: 500; color: #A1A1AA;
}
.nav-item.active {
  background: #1E2313; color: #C6F135; font-weight: 700;
}
.nav-item.active svg { stroke: #C6F135; }

.sidebar-footer {
  border-top: 1px solid #24242B; padding-top: 14px;
  display: flex; align-items: center; gap: 10px; padding-left: 6px;
}
.theme-toggle {
  margin-top: auto; margin-bottom: 14px;
  background: #18181D; border: 1px solid #26262E;
  border-radius: 10px; padding: 3px;
  display: grid; grid-template-columns: 1fr 1fr; gap: 3px;
}
.theme-opt {
  display: flex; align-items: center; justify-content: center; gap: 5px;
  padding: 6px 8px; border-radius: 7px; font-size: 11.5px; font-weight: 600; color: #71717A;
}
.theme-opt.on {
  background: #25252D; color: #FAFAFA;
}
.avatar {
  width: 36px; height: 36px; border-radius: 50%;
  background: #1C1C22; border: 1px solid #2E2E38;
  display: flex; align-items: center; justify-content: center;
  font-size: 12px; font-weight: 700; color: #F4F4F5;
}

/* Main */
.main {
  flex: 1; padding: 28px 36px; display: flex; flex-direction: column; gap: 20px; overflow: hidden;
}
.topbar { display: flex; align-items: center; justify-content: space-between; }
.title { font-size: 24px; font-weight: 700; letter-spacing: -0.6px; color: #FAFAFA; }
.subtitle { font-size: 13px; color: #A1A1AA; margin-top: 3px; }
.top-actions { display: flex; align-items: center; gap: 10px; }

.seg-control {
  display: flex; background: #151519; border: 1px solid #26262E;
  border-radius: 10px; padding: 3px; gap: 2px;
}
.seg { padding: 6px 13px; border-radius: 7px; font-size: 12.5px; font-weight: 600; color: #A1A1AA; }
.seg.on { background: #F4F4F5; color: #0B0B0D; }

.icon-btn {
  width: 38px; height: 38px; border-radius: 10px;
  background: #151519; border: 1px solid #26262E;
  display: flex; align-items: center; justify-content: center; color: #A1A1AA;
}
.btn-primary {
  background: #C6F135; color: #0B0B0D;
  padding: 10px 16px; border-radius: 10px; font-size: 13px; font-weight: 700;
  display: inline-flex; align-items: center; gap: 7px;
}
.btn-secondary {
  background: #1C1C22; color: #F4F4F5; border: 1px solid #2E2E38;
  padding: 9px 14px; border-radius: 10px; font-size: 12.5px; font-weight: 600;
  display: inline-flex; align-items: center; gap: 6px;
}

/* Cards */
.card {
  background: #151519; border: 1px solid #26262E;
  border-radius: 16px; padding: 20px 22px;
}
.card-sub {
  background: #1C1C22; border: 1px solid #2A2A34;
  border-radius: 12px; padding: 13px 15px;
}
.card-head {
  display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px;
}
.card-label {
  font-size: 13.5px; font-weight: 600; color: #A1A1AA;
  display: flex; align-items: center; gap: 7px;
}
.card-title { font-size: 15px; font-weight: 700; color: #FAFAFA; letter-spacing: -0.2px; }

/* Pills */
.pill {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 11.5px; font-weight: 600; padding: 4px 10px; border-radius: 999px;
}
.p-volt { background: #1E2313; color: #C6F135; }
.p-green { background: #11241E; color: #34D399; }
.p-rose { background: #261519; color: #FB7185; }
.p-blue { background: #10212B; color: #38BDF8; }
.p-amber { background: #261E11; color: #FBBF24; }
.p-muted { background: #1E1E25; color: #A1A1AA; }

.grid { display: grid; gap: 18px; }
.g-2 { grid-template-columns: 1fr 1fr; }
.g-3 { grid-template-columns: 1fr 1fr 1fr; }
.bar-track { height: 7px; border-radius: 999px; background: #27272F; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; }

table { width: 100%; border-collapse: collapse; font-size: 13px; }
th {
  text-align: left; color: #71717A; font-weight: 600; padding: 8px 10px;
  border-bottom: 1px solid #26262E; font-size: 11.5px; text-transform: uppercase; letter-spacing: 0.5px;
}
td { padding: 11px 10px; border-bottom: 1px solid #1E1E24; color: #E4E4E7; }
tr:last-child td { border-bottom: none; }

.input-box {
  display: flex; align-items: center; gap: 10px;
  background: #1C1C22; border: 1.5px solid #2C2C36;
  border-radius: 12px; padding: 10px 12px 10px 15px;
}
"""


def sidebar(active):
    nav_top = [
        ("dash", "home", "Bugün"),
        ("gym", "dumbbell", "Antrenman"),
        ("pantry", "chef", "Mutfağım & Tarifler"),
        ("cart", "bag", "Alışveriş Sepeti"),
        ("supp", "pill", "Takviyeler"),
    ]
    top_html = ""
    for k, ic, lbl in nav_top:
        cls = "nav-item active" if k == active else "nav-item"
        top_html += f'<div class="{cls}">{ICONS[ic]} {lbl}</div>'

    p_cls = "nav-item active" if active == "profile" else "nav-item"
    return f"""
    <aside class="sidebar">
      <div class="brand">
        <div class="logo-mark">M</div>
        <div>
          <div class="brand-txt">Mova</div>
          <div class="brand-sub">Beslenme &amp; Antrenman</div>
        </div>
      </div>
      <div class="nav-sec">Genel Bakış</div>
      {top_html}
      <div class="nav-sec" style="margin-top:12px;">Hesap</div>
      <div class="{p_cls}">{ICONS['user']} Profil &amp; Kısıtlar</div>
      <div class="theme-toggle">
        <div class="theme-opt on">{ICONS['moon']} Koyu</div>
        <div class="theme-opt">{ICONS['sun']} Açık</div>
      </div>
      <div class="sidebar-footer">
        <div class="avatar">EK</div>
        <div>
          <div style="font-size:13px; font-weight:700; color:#FAFAFA;">Elif Kavak</div>
          <div style="font-size:11.5px; color:#71717A;">Kas Kazanımı • 59,5 kg</div>
        </div>
      </div>
    </aside>"""


def page(active, inner):
    return f"""<!DOCTYPE html><html lang="tr"><head><meta charset="UTF-8"><style>{BASE_CSS}</style></head>
<body>{sidebar(active)}<main class="main">{inner}</main></body></html>"""


# ==============================================================================
# SCREEN 1: PROFIL, METABOLIK HEDEF & ALERJEN KALKANI
# ==============================================================================
s1 = page("profile", f"""
  <div class="topbar">
    <div>
      <div class="title">Profil ve Beslenme Kısıtları</div>
      <div class="subtitle">Vücut ölçülerin, hedefin ve kaçınman gereken gıdalar tüm planlarını otomatik şekillendirir.</div>
    </div>
    <div class="top-actions">
      <span class="pill p-green">{ICONS['shield']} Alerjen Koruması Açık</span>
      <div class="btn-primary">Değişiklikleri Kaydet</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.38fr 1fr; flex: 1;">
    <div class="card" style="display:flex; flex-direction:column; gap:18px;">
      <div class="card-title">Kişisel Ölçüler ve Antrenman Ortamı</div>
      <div class="grid g-2" style="gap:12px;">
        <div class="card-sub">
          <div style="font-size:11.5px; color:#71717A; margin-bottom:5px;">Boy</div>
          <div class="tnum" style="font-size:21px; font-weight:700;">168 <span style="font-size:13px; color:#71717A; font-weight:500;">cm</span></div>
        </div>
        <div class="card-sub">
          <div style="font-size:11.5px; color:#71717A; margin-bottom:5px;">Kilo</div>
          <div class="tnum" style="font-size:21px; font-weight:700;">59,5 <span style="font-size:13px; color:#71717A; font-weight:500;">kg</span></div>
        </div>
        <div class="card-sub">
          <div style="font-size:11.5px; color:#71717A; margin-bottom:5px;">Yaş ve Cinsiyet</div>
          <div style="font-size:16px; font-weight:600;">22 Yaş • Kadın</div>
        </div>
        <div class="card-sub">
          <div style="font-size:11.5px; color:#71717A; margin-bottom:5px;">Antrenman Düzeni</div>
          <div style="font-size:15.5px; font-weight:600; color:#C6F135;">Spor Salonu • Haftada 4 Gün</div>
        </div>
      </div>

      <div>
        <div style="font-size:13px; font-weight:600; color:#A1A1AA; margin-bottom:10px;">Ana Hedefin</div>
        <div class="grid g-3" style="gap:10px;">
          <div style="background:#1E2313; border:1.5px solid #C6F135; border-radius:12px; padding:13px;">
            <div style="font-size:13.5px; font-weight:700; color:#C6F135;">Kas Kazanımı</div>
            <div style="font-size:11.5px; color:#D4D4D8; margin-top:4px;">Temiz büyüme (+250 kcal)<br>Yüksek protein odaklı</div>
          </div>
          <div class="card-sub">
            <div style="font-size:13.5px; font-weight:600; color:#E4E4E7;">Yağ Yakımı</div>
            <div style="font-size:11.5px; color:#71717A; margin-top:4px;">Kalori açığı (-400 kcal)<br>Kas koruyucu tempo</div>
          </div>
          <div class="card-sub">
            <div style="font-size:13.5px; font-weight:600; color:#E4E4E7;">Form Koruma</div>
            <div style="font-size:11.5px; color:#71717A; margin-top:4px;">Dengeli enerji<br>Kondisyon ve zindelik</div>
          </div>
        </div>
      </div>

      <div>
        <div style="font-size:13px; font-weight:600; color:#A1A1AA; margin-bottom:10px;">Gıda Alerjileri ve Hassasiyetler</div>
        <div style="display:flex; flex-wrap:wrap; gap:8px;">
          <span class="pill p-rose" style="padding:7px 12px; font-size:12px; border:1px solid #4C1D28;">{ICONS['x']} Laktoz / Süt Ürünleri</span>
          <span class="pill p-rose" style="padding:7px 12px; font-size:12px; border:1px solid #4C1D28;">{ICONS['x']} Yer Fıstığı &amp; Kuruyemiş</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Gluten</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Yumurta</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Susam</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Deniz Ürünleri</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Soya</span>
        </div>
      </div>

      <div style="margin-top:auto; padding-top:14px; border-top:1px solid #24242B; display:flex; justify-content:space-between; align-items:center;">
        <span style="font-size:12px; color:#71717A;">Haftalık mutfak bütçesi hedefi: <b style="color:#FAFAFA;">550 ₺</b></span>
        <span style="font-size:12px; color:#34D399; font-weight:600;">Verilerin cihazında güvenle saklanır</span>
      </div>
    </div>

    <div style="display:flex; flex-direction:column; gap:18px;">
      <div class="card">
        <div class="card-head">
          <span class="card-title">Hesaplanan Günlük Hedeflerin</span>
          <span class="pill p-volt">Güncel</span>
        </div>
        <div class="grid g-2" style="gap:12px; margin-bottom:14px;">
          <div class="card-sub">
            <div style="font-size:11.5px; color:#71717A;">Bazal Metabolizma</div>
            <div class="tnum" style="font-size:24px; font-weight:800; margin-top:4px;">1.374 <span style="font-size:12px; color:#71717A;">kcal</span></div>
          </div>
          <div class="card-sub">
            <div style="font-size:11.5px; color:#71717A;">Günlük Harcama</div>
            <div class="tnum" style="font-size:24px; font-weight:800; margin-top:4px;">2.130 <span style="font-size:12px; color:#71717A;">kcal</span></div>
          </div>
        </div>
        <div style="background:#1E2313; border:1px solid #36401B; border-radius:14px; padding:16px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <div style="font-size:11.5px; color:#A3C628; font-weight:600; text-transform:uppercase; letter-spacing:0.6px;">Temel Günlük Kalori</div>
            <div class="tnum" style="font-size:32px; font-weight:800; color:#FAFAFA; margin-top:2px;">2.380 <span style="font-size:14px; color:#C6F135;">kcal</span></div>
          </div>
          <div class="tnum" style="text-align:right; font-size:12.5px; line-height:1.7;">
            <div><span style="color:#A1A1AA;">Protein</span> <b style="color:#C6F135;">119 g</b></div>
            <div><span style="color:#A1A1AA;">Karb</span> <b>312 g</b></div>
            <div><span style="color:#A1A1AA;">Yağ</span> <b style="color:#34D399;">72 g</b></div>
          </div>
        </div>
      </div>

      <div class="card" style="flex:1; display:flex; flex-direction:column; gap:14px;">
        <div class="card-head" style="margin-bottom:0;">
          <span class="card-title">Alerjen Koruma Özeti</span>
          <span class="pill p-green">Sıfır Risk</span>
        </div>
        <div style="font-size:13px; color:#A1A1AA; line-height:1.58;">
          <b>Laktoz</b> ve <b>Kuruyemiş</b> içeren tüm yemek tarifleri ve market ürünleri öneri akışından otomatik olarak gizlenir.
        </div>
        <div class="grid g-2" style="gap:10px;">
          <div style="background:#11241E; border:1px solid #1B3D32; border-radius:12px; padding:14px;">
            <div style="font-size:11.5px; color:#6EE7B7;">Sana Uygun Tarif</div>
            <div class="tnum" style="font-size:24px; font-weight:800; color:#34D399; margin-top:3px;">1.064</div>
          </div>
          <div style="background:#261519; border:1px solid #47202A; border-radius:12px; padding:14px;">
            <div style="font-size:11.5px; color:#FDA4AF;">Otomatik Gizlenen</div>
            <div class="tnum" style="font-size:24px; font-weight:800; color:#FB7185; margin-top:3px;">2.256</div>
          </div>
        </div>
        <div style="margin-top:auto; font-size:12px; color:#71717A;">
          Kısıtlarını dilediğin zaman değiştirebilirsin; tarif ve alışveriş listelerin anında yenilenir.
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 2: BUGUN (DASHBOARD KOKPIT)
# ==============================================================================
s2 = page("dash", f"""
  <div class="topbar">
    <div>
      <div class="title">İyi akşamlar, Elif</div>
      <div class="subtitle">Perşembe, 17 Aralık • Üst Vücut A tamamlandı, günlük beslenme hedefin güncellendi.</div>
    </div>
    <div class="top-actions">
      <div class="seg-control">
        <div class="seg on">Bugün</div><div class="seg">Bu Hafta</div><div class="seg">Aylık</div>
      </div>
      <div class="icon-btn">{ICONS['bell']}</div>
      <div class="btn-primary">{ICONS['plus']} Öğün Ekle</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.55fr 1fr 1fr 1.15fr;">
    <div class="card" style="display:flex; align-items:center; gap:22px;">
      <svg width="136" height="136" viewBox="0 0 150 150" style="flex-shrink:0;">
        <circle cx="75" cy="75" r="60" stroke="#27272F" stroke-width="11" fill="none"/>
        <circle cx="75" cy="75" r="60" stroke="#C6F135" stroke-width="11" fill="none"
                stroke-dasharray="377" stroke-dashoffset="118" stroke-linecap="round" transform="rotate(-90 75 75)"/>
        <text x="75" y="72" text-anchor="middle" fill="#FAFAFA" font-size="25" font-weight="800" font-family="Inter">905</text>
        <text x="75" y="91" text-anchor="middle" fill="#71717A" font-size="11" font-weight="600" font-family="Inter">kcal kaldı</text>
      </svg>
      <div style="flex:1; display:flex; flex-direction:column; gap:8px;">
        <div style="font-size:11.5px; font-weight:600; color:#71717A; text-transform:uppercase; letter-spacing:0.6px;">Günlük Kalori Dengesi</div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#A1A1AA;">Temel Hedef</span><b>2.380 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#FB7185;">Antrenman Eforu</span><b style="color:#FB7185;">+465 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px; border-top:1px solid #26262E; padding-top:7px;"><span style="color:#A1A1AA;">Toplam Kota</span><b>2.845 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#A1A1AA;">Alınan</span><b>1.940 kcal</b></div>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:4px;">
        <span class="card-label">{ICONS['flame']} Antrenman</span>
        <span class="pill p-rose">Zorluk 8/10</span>
      </div>
      <div>
        <div class="tnum" style="font-size:30px; font-weight:800; letter-spacing:-0.8px;">+465 <span style="font-size:14px; font-weight:600; color:#71717A;">kcal</span></div>
        <div style="font-size:12.5px; color:#A1A1AA; margin-top:4px;">Üst Vücut A • 55 dakika</div>
      </div>
      <div style="background:#261519; color:#FDA4AF; border-radius:10px; padding:9px 11px; font-size:11.8px; font-weight:600;">
        Toparlanma için protein hedefin +16 g artırıldı.
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:4px;">
        <span class="card-label">{ICONS['droplet']} Su Takibi</span>
        <span class="pill p-blue">%79</span>
      </div>
      <div>
        <div class="tnum" style="font-size:28px; font-weight:800; letter-spacing:-0.8px;">2,75 <span style="font-size:14px; font-weight:600; color:#71717A;">/ 3,50 L</span></div>
        <div class="bar-track" style="margin-top:10px;"><div class="bar-fill" style="width:79%; background:#38BDF8;"></div></div>
      </div>
      <div style="display:flex; align-items:center; justify-content:space-between; background:#10212B; color:#38BDF8; border-radius:10px; padding:8px 11px; font-size:11.5px; font-weight:600;">
        <span>Kreatin (+500 ml) dahil</span>
        <span style="font-weight:800;">+250 ml</span>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:6px;"><span class="card-label">Makro Hedefleri</span></div>
      <div style="display:flex; flex-direction:column; gap:11px;">
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#A1A1AA;">Protein</span><b>114 / 135 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:84%; background:#C6F135;"></div></div>
        </div>
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#A1A1AA;">Karbonhidrat</span><b>228 / 345 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:66%; background:#FB7185;"></div></div>
        </div>
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#A1A1AA;">Yağ</span><b>58 / 76 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:76%; background:#34D399;"></div></div>
        </div>
      </div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.32fr 1fr; flex: 1;">
    <div style="display:flex; flex-direction:column; gap:18px;">
      <div class="card">
        <div class="card-head">
          <span class="card-title">Hızlı Öğün Ekle</span>
          <span style="font-size:12px; color:#71717A;">Ne yediğini günlük dilde yaz, değerleri otomatik hesaplansın</span>
        </div>
        <div class="input-box">
          <span style="color:#71717A; display:flex;">{ICONS['mic']}</span>
          <div style="flex:1; font-size:13.5px; font-weight:500;">180g ızgara tavuk göğsü, 1 tabak bulgur pilavı ve 1 ölçek whey</div>
          <div class="btn-primary" style="padding:8px 14px; font-size:12.5px;">Kaydet</div>
        </div>
        <div class="grid g-3" style="gap:10px; margin-top:12px;">
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Izgara Tavuk Göğsü</div>
            <div style="font-size:11.5px; color:#71717A; margin-top:2px;">180 g • 297 kcal</div>
            <div style="font-size:11.5px; color:#C6F135; font-weight:700; margin-top:5px;">55,8 g protein</div>
          </div>
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Bulgur Pilavı</div>
            <div style="font-size:11.5px; color:#71717A; margin-top:2px;">1 tabak • 240 kcal</div>
            <div style="font-size:11.5px; color:#A1A1AA; font-weight:600; margin-top:5px;">7,2 g protein</div>
          </div>
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Whey İzole</div>
            <div style="font-size:11.5px; color:#71717A; margin-top:2px;">1 ölçek • 118 kcal</div>
            <div style="font-size:11.5px; color:#34D399; font-weight:700; margin-top:5px;">25,0 g protein</div>
          </div>
        </div>
      </div>

      <div class="card" style="flex:1; display:flex; align-items:center; justify-content:space-between; gap:18px;">
        <div style="display:flex; flex-direction:column; gap:7px;">
          <div style="display:flex; align-items:center; gap:8px;">
            <span class="pill p-green">{ICONS['shield']} Laktozsuz &amp; Fıstıksız</span>
            <span class="pill p-volt">Dolabındakilerle %88 uyumlu</span>
          </div>
          <div style="font-size:16.5px; font-weight:700; letter-spacing:-0.3px;">Akşam Önerisi: Tavuklu Sebzeli Sote</div>
          <div style="font-size:12.5px; color:#A1A1AA;">25 dk hazırlık • 540 kcal • 44 g protein • Kalan makrona tam uyuyor, sadece 1 eksik malzeme.</div>
        </div>
        <div style="display:flex; flex-direction:column; align-items:flex-end; gap:8px; flex-shrink:0;">
          <div class="btn-primary">Tarife Git {ICONS['arrow']}</div>
          <span style="font-size:11.5px; color:#34D399; font-weight:600;">Bu hafta sepette 148 ₺ tasarruf</span>
        </div>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column;">
      <div class="card-head">
        <span class="card-title">Bugünün Günlüğü</span>
        <span style="font-size:12px; font-weight:600; color:#C6F135;">Tümünü Gör</span>
      </div>
      <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
        <div style="display:flex; justify-content:space-between; padding:11px 0; border-bottom:1px solid #24242B;">
          <div><div style="font-size:13.5px; font-weight:600;">Yulaf, 3 Yumurta ve Muz</div><div style="font-size:12px; color:#71717A;">Kahvaltı • 08:30</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">540 kcal</div><div style="font-size:11.5px; color:#A1A1AA;">32 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:11px 0; border-bottom:1px solid #24242B;">
          <div><div style="font-size:13.5px; font-weight:600;">Mercimek Çorbası &amp; Pirinç Pilavı</div><div style="font-size:12px; color:#71717A;">Öğle Yemeği • 13:15 • Ev tarifi</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">620 kcal</div><div style="font-size:11.5px; color:#A1A1AA;">24 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:11px 0; border-bottom:1px solid #24242B;">
          <div><div style="font-size:13.5px; font-weight:600; color:#FB7185;">Üst Vücut A Antrenmanı</div><div style="font-size:12px; color:#71717A;">17:45 • Yeni Bench Press 1RM: 68,3 kg</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700; color:#FB7185;">+465 kcal</div><div style="font-size:11.5px; color:#A1A1AA;">14.820 kg hacim</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:11px 0; border-bottom:1px solid #24242B;">
          <div><div style="font-size:13.5px; font-weight:600;">Kreatin (5 g) + Whey İzole</div><div style="font-size:12px; color:#71717A;">Takviye • 18:50 • Su hedefi +500 ml</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">118 kcal</div><div style="font-size:11.5px; color:#34D399;">+25 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:11px 0 0;">
          <div><div style="font-size:13.5px; font-weight:600;">Izgara Tavuk &amp; Bulgur Pilavı</div><div style="font-size:12px; color:#71717A;">Akşam • 20:10</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">537 kcal</div><div style="font-size:11.5px; color:#A1A1AA;">63 g protein</div></div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 3: ANTRENMAN, 1RM GELISIMI & ALET DOLU ALTERNATIF
# ==============================================================================
s3 = page("gym", f"""
  <div class="topbar">
    <div>
      <div class="title">Üst Vücut A — Kuvvet &amp; Hipertrofi</div>
      <div class="subtitle">4 Günlük Üst/Alt Program • Haftalık toplam hacmin geçen haftaya göre %6,4 arttı.</div>
    </div>
    <div class="top-actions">
      <div class="btn-secondary">{ICONS['sliders']} Programı Düzenle</div>
      <div class="btn-primary">{ICONS['check']} Antrenmanı Bitir (+465 kcal)</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.48fr 1fr; flex: 1;">
    <div style="display:flex; flex-direction:column; gap:18px;">
      <div class="card">
        <div class="card-head">
          <span class="card-title">Bugünkü Hareketler</span>
          <span class="pill p-green">{ICONS['trend']} Haftalık Hacim: 14.820 kg</span>
        </div>
        <table class="tnum">
          <thead><tr><th>Hareket</th><th>Set × Tekrar</th><th>Ağırlık</th><th>Tahmini 1RM</th><th>Durum</th></tr></thead>
          <tbody>
            <tr style="background:#1B1D16;">
              <td><b>Barbell Bench Press</b><br><span style="font-size:11.5px; color:#A1A1AA;">Göğüs • Barbell</span></td>
              <td>4 × 8</td>
              <td><b>55 kg</b></td>
              <td><span class="pill p-volt">68,3 kg</span></td>
              <td><span class="pill p-amber">{ICONS['swap']} Alet Dolu</span></td>
            </tr>
            <tr>
              <td><b>Incline Dumbbell Press</b><br><span style="font-size:11.5px; color:#71717A;">Üst Göğüs • Dambıl</span></td>
              <td>3 × 10</td>
              <td><b>20 kg × 2</b></td>
              <td><span class="pill p-green">53,3 kg</span></td>
              <td><span class="pill p-green">{ICONS['check']} Tamam</span></td>
            </tr>
            <tr>
              <td><b>Lat Pulldown (Geniş Tutuş)</b><br><span style="font-size:11.5px; color:#71717A;">Sırt • Kablo</span></td>
              <td>4 × 10</td>
              <td><b>45 kg</b></td>
              <td><span class="pill p-muted">60,0 kg</span></td>
              <td><span class="pill p-green">{ICONS['check']} Tamam</span></td>
            </tr>
            <tr>
              <td><b>Overhead Dumbbell Press</b><br><span style="font-size:11.5px; color:#71717A;">Omuz • Dambıl</span></td>
              <td>3 × 10</td>
              <td><b>14 kg × 2</b></td>
              <td><span class="pill p-muted">37,3 kg</span></td>
              <td><span class="pill p-blue">Aktif Set</span></td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="card" style="flex:1; display:flex; flex-direction:column;">
        <div class="card-head">
          <span class="card-title">Bench Press 1RM Kuvvet Gelişimi (Son 6 Hafta)</span>
          <span class="pill p-volt">Gelecek hafta +2,5 kg önerisi</span>
        </div>
        <div style="display:flex; align-items:center; gap:20px; flex:1;">
          <svg width="510" height="180" viewBox="0 0 510 180" style="flex:1;">
            <defs>
              <linearGradient id="voltFade" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#C6F135" stop-opacity="0.24"/>
                <stop offset="100%" stop-color="#C6F135" stop-opacity="0.0"/>
              </linearGradient>
            </defs>
            <g stroke="#24242C" stroke-width="1">
              <line x1="40" y1="24" x2="490" y2="24"/><line x1="40" y1="64" x2="490" y2="64"/>
              <line x1="40" y1="104" x2="490" y2="104"/><line x1="40" y1="144" x2="490" y2="144"/>
            </g>
            <g fill="#71717A" font-size="10.5" font-family="Inter">
              <text x="4" y="28">70 kg</text><text x="4" y="68">65 kg</text><text x="4" y="108">60 kg</text><text x="4" y="148">55 kg</text>
              <text x="58" y="166">Hft 1</text><text x="140" y="166">Hft 2</text><text x="222" y="166">Hft 3</text>
              <text x="304" y="166">Hft 4</text><text x="386" y="166">Hft 5</text><text x="462" y="166" fill="#FAFAFA" font-weight="700">Bugün</text>
            </g>
            <path d="M 66,132 L 148,118 L 230,104 L 312,82 L 394,64 L 474,38 L 474,144 L 66,144 Z" fill="url(#voltFade)"/>
            <polyline fill="none" stroke="#C6F135" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"
                      points="66,132 148,118 230,104 312,82 394,64 474,38"/>
            <g fill="#0B0B0D" stroke="#C6F135" stroke-width="2.5">
              <circle cx="66" cy="132" r="4.5"/><circle cx="148" cy="118" r="4.5"/><circle cx="230" cy="104" r="4.5"/>
              <circle cx="312" cy="82" r="4.5"/><circle cx="394" cy="64" r="4.5"/><circle cx="474" cy="38" r="5.5" fill="#C6F135"/>
            </g>
            <rect x="404" y="9" width="84" height="22" rx="6" fill="#1E2313" stroke="#36401B"/>
            <text x="446" y="24" text-anchor="middle" fill="#C6F135" font-size="11" font-weight="700" font-family="Inter">68,3 kg</text>
          </svg>
          <div class="card-sub" style="width:180px;">
            <div style="font-size:11px; color:#71717A; font-weight:600; text-transform:uppercase;">Kuvvet Özeti</div>
            <div class="tnum" style="font-size:22px; font-weight:800; color:#C6F135; margin:6px 0;">+9,8 kg</div>
            <div style="font-size:11.5px; color:#A1A1AA; line-height:1.5;">Son 2 haftada hedef tekrarları zorlanmadan tamamladın. Bir sonraki antrenmanda <b>57,5 kg</b> deneyebilirsin.</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Right: Smart Substitution Panel -->
    <div class="card" style="display:flex; flex-direction:column; gap:14px;">
      <div class="card-head" style="margin-bottom:0;">
        <span class="card-title">Alet Dolu mu? Hemen Değiştir</span>
        <span class="pill p-amber">Alternatifler</span>
      </div>
      <div style="background:#1C1C22; border:1px solid #3F3319; border-radius:12px; padding:13px 14px;">
        <div style="font-size:11px; color:#FBBF24; font-weight:600; text-transform:uppercase; letter-spacing:0.5px;">Değiştirilen Hareket</div>
        <div style="font-size:15.5px; font-weight:700; margin-top:3px;">Barbell Bench Press</div>
        <div style="font-size:12px; color:#A1A1AA; margin-top:2px;">Hedef Kas: Göğüs • Yardımcı: Arka Kol, Ön Omuz</div>
      </div>

      <div style="font-size:12px; font-weight:600; color:#A1A1AA;">Aynı kas grubunu çalıştıran en yakın seçenekler</div>

      <div style="background:#1E2313; border:1.5px solid #C6F135; border-radius:14px; padding:14px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <b style="font-size:14.5px;">Flat Dumbbell Bench Press</b>
          <span class="pill p-volt">%96 Uyum</span>
        </div>
        <div style="font-size:12px; color:#D4D4D8; margin:5px 0 11px;">Ekipman: Dambıl • Önerilen ağırlık: <b>22,5 kg × 2</b></div>
        <div class="btn-primary" style="padding:7px 13px; font-size:12px;">{ICONS['swap']} Bu Hareketle Değiştir</div>
      </div>

      <div class="card-sub">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <b style="font-size:14px;">Machine Chest Press</b>
          <span class="pill p-green">%92 Uyum</span>
        </div>
        <div style="font-size:12px; color:#A1A1AA; margin:5px 0 9px;">Ekipman: Makine • Kontrollü eklem yükü • 50 kg</div>
        <div class="btn-secondary" style="padding:6px 12px; font-size:11.5px;">Seç</div>
      </div>

      <div class="card-sub">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <b style="font-size:14px;">Ağırlıklı Şınav (Ev / Ekipmansız)</b>
          <span class="pill p-blue">%87 Uyum</span>
        </div>
        <div style="font-size:12px; color:#A1A1AA; margin:5px 0 9px;">Ekipman: Vücut Ağırlığı • Evde kolayca uygulanır</div>
        <div class="btn-secondary" style="padding:6px 12px; font-size:11.5px;">Seç</div>
      </div>

      <div style="margin-top:auto; border-top:1px solid #24242B; padding-top:12px; display:flex; justify-content:space-between; align-items:center; font-size:12.5px;">
        <span style="color:#A1A1AA;">Hissedilen Antrenman Zorluğu</span>
        <span class="pill p-rose">8 / 10 (Yoğun)</span>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 4: MUTFAGIM & DOLABINDAKILERLE AKILLI TARIFLER
# ==============================================================================
s4 = page("pantry", f"""
  <div class="topbar">
    <div>
      <div class="title">Mutfağım ve Akıllı Tarifler</div>
      <div class="subtitle">Evdeki malzemelerine ve kalan günlük makrona göre seçilmiş, sıfır israflı Türk mutfağı tarifleri.</div>
    </div>
    <div class="top-actions">
      <span class="pill p-green">{ICONS['shield']} Laktozsuz &amp; Fıstıksız Filtre Açık</span>
      <div class="btn-primary">{ICONS['plus']} Malzeme Ekle</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 0.88fr 1.62fr; flex: 1;">
    <div class="card" style="display:flex; flex-direction:column; gap:16px;">
      <div class="card-head" style="margin-bottom:0;">
        <span class="card-title">Buzdolabımdakiler</span>
        <span class="pill p-volt">9 Malzeme</span>
      </div>
      <div class="input-box" style="padding:9px 12px;">
        <span style="color:#71717A; display:flex;">{ICONS['search']}</span>
        <span style="font-size:12.5px; color:#71717A;">Malzeme ara veya ekle...</span>
      </div>
      <div style="display:flex; flex-wrap:wrap; gap:7px;">
        <span class="pill p-volt" style="padding:6px 11px;">Tavuk Göğsü (500 g)</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Kuru Soğan</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Yeşil Biber</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Domates</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Pirinç</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Zeytinyağı</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Sarımsak</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Domates Salçası</span>
        <span class="pill p-muted" style="padding:6px 11px; color:#E4E4E7;">Yumurta (6 ad.)</span>
      </div>

      <div style="border-top:1px solid #24242B; padding-top:14px; display:flex; flex-direction:column; gap:9px;">
        <div style="font-size:12px; font-weight:600; color:#A1A1AA;">Tercihler</div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#A1A1AA;">Öğün Türü</span><b>Ana Yemek</b>
        </div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#A1A1AA;">Kalan Kalorine Uygun</span><b style="color:#C6F135;">En fazla 905 kcal</b>
        </div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#A1A1AA;">Hazırlama Süresi</span><b>En fazla 35 dk</b>
        </div>
      </div>

      <div style="margin-top:auto;">
        <div class="btn-primary" style="width:100%; justify-content:center; padding:12px;">Tarifleri Yenile</div>
      </div>
    </div>

    <div style="display:flex; flex-direction:column; gap:14px;">
      <!-- Recipe 1 -->
      <div class="card" style="border-color:#36401B; background:#161814;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
          <div style="display:flex; align-items:center; gap:9px;">
            <b style="font-size:17px;">Tavuklu Sebzeli Sote &amp; Pirinç Pilavı</b>
            <span class="pill p-green">{ICONS['shield']} Güvenli</span>
          </div>
          <span class="pill p-volt" style="font-size:12px;">%94 Uyumlu</span>
        </div>
        <div class="tnum" style="font-size:12.5px; color:#A1A1AA; margin-bottom:12px; display:flex; gap:14px; align-items:center;">
          <span style="display:inline-flex; align-items:center; gap:4px;">{ICONS['clock']} 25 dk pişirme</span>
          <span>540 kcal</span>
          <b style="color:#FAFAFA;">44 g protein</b>
          <span>Kolay</span>
        </div>
        <div style="display:flex; gap:12px; font-size:12px; margin-bottom:13px;">
          <div style="flex:1; background:#11241E; border:1px solid #1C3D31; border-radius:10px; padding:9px 12px; color:#D1FAE5;">
            <b style="color:#34D399;">Evde Var (7/8):</b> tavuk göğsü, soğan, yeşil biber, domates, sarımsak, zeytinyağı, salça
          </div>
          <div style="width:205px; background:#261519; border:1px solid #441E28; border-radius:10px; padding:9px 12px; color:#FECDD3;">
            <b style="color:#FB7185;">Eksik (1):</b> kekik
          </div>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="font-size:12px; color:#A1A1AA;">Kalan protein hedefinin tamamını karşılar.</span>
          <div style="display:flex; gap:8px;">
            <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Yapılışı Gör</div>
            <div class="btn-primary" style="padding:7px 13px; font-size:12px;">{ICONS['bag']} Eksiği Sepete Ekle</div>
          </div>
        </div>
      </div>

      <!-- Recipe 2 -->
      <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
          <div style="display:flex; align-items:center; gap:9px;">
            <b style="font-size:16px;">Fırında Sebzeli Tavuk Güveç</b>
            <span class="pill p-green">{ICONS['shield']} Güvenli</span>
          </div>
          <span class="pill p-muted" style="color:#FAFAFA;">%89 Uyumlu</span>
        </div>
        <div class="tnum" style="font-size:12.5px; color:#A1A1AA; margin-bottom:10px; display:flex; gap:14px;">
          <span>30 dk pişirme</span><span>485 kcal</span><b style="color:#FAFAFA;">41 g protein</b>
        </div>
        <div style="display:flex; gap:12px; font-size:12px; margin-bottom:12px;">
          <div style="flex:1; background:#1C1C22; border-radius:10px; padding:8px 12px; color:#D4D4D8;">
            <b style="color:#34D399;">Evde Var (6/8):</b> tavuk, soğan, domates, biber, sarımsak, zeytinyağı
          </div>
          <div style="width:205px; background:#1C1C22; border-radius:10px; padding:8px 12px; color:#FDA4AF;">
            <b>Eksik (2):</b> patates, mantar
          </div>
        </div>
        <div style="display:flex; justify-content:flex-end; gap:8px;">
          <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Yapılışı Gör</div>
          <div class="btn-secondary" style="padding:7px 13px; font-size:12px; border-color:#C6F135; color:#C6F135;">Eksikleri Sepete Ekle</div>
        </div>
      </div>

      <!-- Recipe 3 -->
      <div class="card" style="padding:16px 22px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
          <div style="display:flex; align-items:center; gap:9px;">
            <b style="font-size:16px;">Domatesli Biberli Protein Menemen</b>
            <span class="pill p-green">{ICONS['shield']} Güvenli</span>
          </div>
          <span class="pill p-blue">%86 Uyumlu</span>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="font-size:12.5px; color:#34D399; font-weight:600;">Eksik malzeme yok — 12 dakikada hemen pişirebilirsin (390 kcal • 26 g protein).</span>
          <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Öğün Olarak Ekle {ICONS['arrow']}</div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 5: BUTCE DOSTU HAFTALIK ALISVERIS SEPETI
# ==============================================================================
s5 = page("cart", f"""
  <div class="topbar">
    <div>
      <div class="title">Haftalık Alışveriş Sepeti</div>
      <div class="subtitle">Evdeki malzemelerin düşüldü; belirlediğin 550 ₺ bütçe içinde en yüksek proteinli liste hazırlandı.</div>
    </div>
    <div class="top-actions">
      <span class="pill p-green">{ICONS['check']} Bütçe İçinde (492 ₺)</span>
      <div class="btn-primary">Listeyi Yeniden Hesapla</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.48fr 1fr; flex: 1;">
    <div class="card" style="display:flex; flex-direction:column;">
      <div class="card-head">
        <span class="card-title">Alınacaklar (6 Ürün)</span>
        <span class="pill p-muted">4 ürün evde olduğu için çıkarıldı</span>
      </div>
      <table class="tnum">
        <thead><tr><th style="width:42px;"></th><th>Ürün</th><th>Reyon</th><th>Protein</th><th style="text-align:right;">Tahmini Fiyat</th></tr></thead>
        <tbody>
          <tr>
            <td><div style="width:18px; height:18px; border:1.8px solid #52525B; border-radius:5px;"></div></td>
            <td><b>Tavuk Göğsü Fileto (1 kg)</b><br><span style="font-size:11.5px; color:#34D399;">En verimli protein seçimi</span></td>
            <td><span class="pill p-rose">Kasap</span></td>
            <td><b>230 g</b></td>
            <td style="text-align:right;"><b>185 ₺</b></td>
          </tr>
          <tr>
            <td><div style="width:18px; height:18px; border:1.8px solid #52525B; border-radius:5px;"></div></td>
            <td><b>Kırmızı Mercimek (1 kg)</b><br><span style="font-size:11.5px; color:#71717A;">Bitkisel protein &amp; lif</span></td>
            <td><span class="pill p-muted">Bakliyat</span></td>
            <td><b>240 g</b></td>
            <td style="text-align:right;"><b>58 ₺</b></td>
          </tr>
          <tr>
            <td><div style="width:18px; height:18px; border:1.8px solid #52525B; border-radius:5px;"></div></td>
            <td><b>Yulaf Ezmesi (1 kg)</b><br><span style="font-size:11.5px; color:#71717A;">Haftalık kahvaltı için</span></td>
            <td><span class="pill p-muted">Kuru Gıda</span></td>
            <td><b>130 g</b></td>
            <td style="text-align:right;"><b>64 ₺</b></td>
          </tr>
          <tr>
            <td><div style="width:18px; height:18px; border:1.8px solid #52525B; border-radius:5px;"></div></td>
            <td><b>Köy Yumurtası (15'li)</b><br><span style="font-size:11.5px; color:#71717A;">Evdeki 6 adet düşüldü</span></td>
            <td><span class="pill p-blue">Kahvaltılık</span></td>
            <td><b>95 g</b></td>
            <td style="text-align:right;"><b>75 ₺</b></td>
          </tr>
          <tr>
            <td><div style="width:18px; height:18px; background:#C6F135; color:#0B0B0D; border-radius:5px; display:flex; align-items:center; justify-content:center;">{ICONS['check']}</div></td>
            <td><span style="text-decoration:line-through; color:#71717A;">Ispanak &amp; Mantar (750 g)</span></td>
            <td><span class="pill p-green">Manav</span></td>
            <td style="color:#71717A;">22 g</td>
            <td style="text-align:right; color:#71717A;">68 ₺</td>
          </tr>
          <tr>
            <td><div style="width:18px; height:18px; background:#C6F135; color:#0B0B0D; border-radius:5px; display:flex; align-items:center; justify-content:center;">{ICONS['check']}</div></td>
            <td><span style="text-decoration:line-through; color:#71717A;">Patates &amp; Mevsim Yeşilliği</span></td>
            <td><span class="pill p-green">Manav</span></td>
            <td style="color:#71717A;">14 g</td>
            <td style="text-align:right; color:#71717A;">42 ₺</td>
          </tr>
        </tbody>
      </table>

      <div style="margin-top:auto; background:#1C1C22; border:1px solid #2A2A34; border-radius:12px; padding:12px 15px; display:flex; justify-content:space-between; align-items:center;">
        <span style="font-size:12.5px; color:#D4D4D8;">Zeytinyağı, pirinç, salça ve soğan dolabında olduğu için listeden çıkarıldı.</span>
        <span class="pill p-green">-148 ₺ İsraf Önleme</span>
      </div>
    </div>

    <div style="display:flex; flex-direction:column; gap:18px;">
      <div class="card">
        <div class="card-head">
          <span class="card-title">Bütçe ve Tasarruf Özeti</span>
          <span class="pill p-volt">%23,1 Tasarruf</span>
        </div>
        <div style="margin-bottom:16px;">
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px; margin-bottom:7px;">
            <span style="color:#A1A1AA;">Haftalık Bütçe Sınırın</span>
            <b style="color:#C6F135; font-size:15px;">550 ₺</b>
          </div>
          <div class="bar-track" style="height:9px;"><div class="bar-fill" style="width:89%; background:#C6F135;"></div></div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:11.5px; color:#71717A; margin-top:5px;">
            <span>Sepet Tutarı: 492 ₺</span><span>Kalan Bütçe: 58 ₺</span>
          </div>
        </div>

        <div class="grid g-2" style="gap:10px; margin-bottom:14px;">
          <div class="card-sub">
            <div style="font-size:11.5px; color:#71717A;">Standart Alışveriş</div>
            <div class="tnum" style="font-size:22px; font-weight:700; color:#71717A; text-decoration:line-through; margin-top:3px;">640 ₺</div>
          </div>
          <div style="background:#11241E; border:1px solid #1C3D31; border-radius:12px; padding:13px 15px;">
            <div style="font-size:11.5px; color:#6EE7B7;">Akıllı Sepetin</div>
            <div class="tnum" style="font-size:24px; font-weight:800; color:#34D399; margin-top:3px;">492 ₺</div>
          </div>
        </div>

        <div class="card-sub tnum" style="display:flex; flex-direction:column; gap:7px; font-size:12.5px;">
          <div style="display:flex; justify-content:space-between;"><span style="color:#A1A1AA;">Toplam Haftalık Protein</span><b style="color:#FAFAFA;">731 g (%100 Hedef)</b></div>
          <div style="display:flex; justify-content:space-between;"><span style="color:#A1A1AA;">Gram Protein Maliyeti</span><b style="color:#34D399;">0,67 ₺ / g</b></div>
          <div style="display:flex; justify-content:space-between;"><span style="color:#A1A1AA;">Alerjen Kontrolü</span><b style="color:#34D399;">Laktoz &amp; Fıstık Yok</b></div>
        </div>
      </div>

      <div class="card" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <div class="card-title" style="margin-bottom:8px;">Esnek Bütçe Güvencesi</div>
          <div style="font-size:12.5px; color:#A1A1AA; line-height:1.6;">
            Bütçeni çok daha düşük bir sınıra çekersen (örneğin 300 ₺), uygulama hata vermek yerine en yüksek protein/fiyat oranına sahip alternatif listeyi otomatik olarak önerir.
          </div>
        </div>
        <div class="btn-secondary" style="justify-content:center; width:100%;">Alınanları Buzdolabıma Aktar {ICONS['arrow']}</div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 6: TAKVIYELER & HAFTALIK ILERLEME
# ==============================================================================
s6 = page("supp", f"""
  <div class="topbar">
    <div>
      <div class="title">Takviyeler ve Haftalık İlerleme</div>
      <div class="subtitle">Günlük takviye düzenin protein sayacına ve su hedefine otomatik yansır.</div>
    </div>
    <div class="top-actions">
      <span class="pill p-blue">{ICONS['droplet']} Kreatin: +500 ml Su Aktif</span>
      <div class="btn-primary">{ICONS['plus']} Takviye Ekle</div>
    </div>
  </div>

  <div class="grid g-3">
    <div class="card">
      <div class="card-head" style="margin-bottom:8px;">
        <span class="card-title">Whey Protein İzole</span>
        <span class="pill p-green">{ICONS['check']} 18:50</span>
      </div>
      <div style="font-size:12.5px; color:#A1A1AA; margin-bottom:14px;">1 Ölçek (30 g) • Laktozsuz İzole</div>
      <div style="background:#1E2313; color:#C6F135; border-radius:10px; padding:9px 12px; font-size:12px; font-weight:600;">
        Günlük protein sayacına +25 g eklendi.
      </div>
    </div>

    <div class="card" style="border-color:#1E3A4C;">
      <div class="card-head" style="margin-bottom:8px;">
        <span class="card-title">Kreatin Monohidrat</span>
        <span class="pill p-green">{ICONS['check']} 18:50</span>
      </div>
      <div style="font-size:12.5px; color:#A1A1AA; margin-bottom:14px;">5 g • Kesintisiz Seri: <b style="color:#FAFAFA;">18 Gün</b></div>
      <div style="background:#10212B; color:#38BDF8; border-radius:10px; padding:9px 12px; font-size:12px; font-weight:600;">
        Su hedefin 3,0 L → 3,5 L (+500 ml) güncellendi.
      </div>
    </div>

    <div class="card">
      <div class="card-head" style="margin-bottom:8px;">
        <span class="card-title">Vitamin D3 + Omega-3</span>
        <span class="pill p-amber">Bekliyor</span>
      </div>
      <div style="font-size:12.5px; color:#A1A1AA; margin-bottom:14px;">2000 IU + 1000 mg • Akşam yemeğiyle</div>
      <div class="btn-primary" style="width:100%; justify-content:center; padding:8px 12px; font-size:12.5px;">Aldım Olarak İşaretle</div>
    </div>
  </div>

  <div class="grid g-2" style="flex:1;">
    <div class="card" style="display:flex; flex-direction:column;">
      <div class="card-head">
        <span class="card-title">7 Günlük Kalori Uyumu</span>
        <span class="pill p-volt">Ort. Sapma: 38 kcal</span>
      </div>
      <svg width="100%" height="232" viewBox="0 0 540 232" style="margin-top:6px;">
        <g stroke="#24242C" stroke-width="1">
          <line x1="42" y1="24" x2="520" y2="24"/><line x1="42" y1="74" x2="520" y2="74"/>
          <line x1="42" y1="124" x2="520" y2="124"/><line x1="42" y1="174" x2="520" y2="174"/>
        </g>
        <g fill="#71717A" font-size="10.5" font-family="Inter">
          <text x="2" y="28">3000</text><text x="2" y="78">2500</text><text x="2" y="128">2000</text><text x="2" y="178">1500</text>
        </g>
        <g font-family="Inter" font-size="11">
          <rect x="62" y="44" width="20" height="150" rx="5" fill="#2A2A34"/><rect x="85" y="49" width="20" height="145" rx="5" fill="#C6F135"/>
          <text x="83" y="214" text-anchor="middle" fill="#A1A1AA">Pzt</text>
          <rect x="128" y="84" width="20" height="110" rx="5" fill="#2A2A34"/><rect x="151" y="88" width="20" height="106" rx="5" fill="#C6F135"/>
          <text x="149" y="214" text-anchor="middle" fill="#A1A1AA">Sal</text>
          <rect x="194" y="38" width="20" height="156" rx="5" fill="#2A2A34"/><rect x="217" y="43" width="20" height="151" rx="5" fill="#C6F135"/>
          <text x="215" y="214" text-anchor="middle" fill="#A1A1AA">Çar</text>
          <rect x="260" y="84" width="20" height="110" rx="5" fill="#2A2A34"/><rect x="283" y="80" width="20" height="114" rx="5" fill="#C6F135"/>
          <text x="281" y="214" text-anchor="middle" fill="#A1A1AA">Per</text>
          <rect x="326" y="42" width="20" height="152" rx="5" fill="#2A2A34"/><rect x="349" y="46" width="20" height="148" rx="5" fill="#C6F135"/>
          <text x="347" y="214" text-anchor="middle" fill="#A1A1AA">Cum</text>
          <rect x="392" y="52" width="20" height="142" rx="5" fill="#2A2A34"/><rect x="415" y="56" width="20" height="138" rx="5" fill="#C6F135"/>
          <text x="413" y="214" text-anchor="middle" fill="#A1A1AA">Cmt</text>
          <rect x="458" y="40" width="20" height="154" rx="5" fill="#2A2A34"/><rect x="481" y="76" width="20" height="118" rx="5" fill="#34D399"/>
          <text x="479" y="214" text-anchor="middle" fill="#FAFAFA" font-weight="700">Bugün</text>
        </g>
      </svg>
      <div style="display:flex; gap:18px; font-size:11.5px; color:#A1A1AA; justify-content:center;">
        <span><b style="color:#52525B;">■</b> Dinamik Hedef</span>
        <span><b style="color:#C6F135;">■</b> Alınan Kalori</span>
        <span><b style="color:#34D399;">■</b> Bugün (Devam)</span>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; gap:12px;">
      <div class="card-head" style="margin-bottom:0;">
        <span class="card-title">Haftalık Performans Özeti</span>
        <span class="pill p-green">%93 Plan Uyumu</span>
      </div>
      <div class="grid g-2 tnum" style="gap:12px; flex:1;">
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:12px; color:#A1A1AA;">Toplam Antrenman Hacmi</div>
          <div style="font-size:26px; font-weight:800;">14.820 <span style="font-size:13px; color:#71717A;">kg</span></div>
          <div style="font-size:11.5px; color:#C6F135; font-weight:600;">Geçen haftaya göre +%6,4</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:12px; color:#A1A1AA;">Mutfak Tasarrufu</div>
          <div style="font-size:26px; font-weight:800; color:#34D399;">148 <span style="font-size:13px;">₺</span></div>
          <div style="font-size:11.5px; color:#A1A1AA;">Akıllı sepet &amp; kiler planı</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:12px; color:#A1A1AA;">Günlük Ortalama Protein</div>
          <div style="font-size:26px; font-weight:800;">126 <span style="font-size:13px; color:#71717A;">g</span></div>
          <div style="font-size:11.5px; color:#34D399; font-weight:600;">Hedefin %98'i karşılandı</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:12px; color:#A1A1AA;">Hidrasyon Ortalaması</div>
          <div style="font-size:26px; font-weight:800; color:#38BDF8;">3,42 <span style="font-size:13px;">L / gün</span></div>
          <div style="font-size:11.5px; color:#A1A1AA;">18 günlük kreatin serisi</div>
        </div>
      </div>
    </div>
  </div>
""")

# ==============================================================================
# BONUS SCREEN: LIGHT MODE PREVIEW (AÇIK TEMA — TEK TIKLA GEÇİŞ)
# ==============================================================================
LIGHT_OVERRIDE_CSS = """
body { background: #F5F5F7; color: #111114; }
.sidebar { background: #FFFFFF; border-right-color: #E4E4E7; }
.logo-mark { background: #111114; color: #C6F135; }
.brand-txt { color: #111114; }
.brand-sub, .nav-sec { color: #71717A; }
.nav-item { color: #52525B; }
.nav-item.active { background: #ECFCCB; color: #365314; }
.nav-item.active svg { stroke: #3F6212; }
.theme-toggle { background: #F4F4F5; border-color: #E4E4E7; }
.theme-opt { color: #71717A; }
.theme-opt.on { background: #FFFFFF; color: #111114; box-shadow: 0 1px 2px rgba(0,0,0,0.08); }
.sidebar-footer { border-top-color: #E4E4E7; }
.avatar { background: #F4F4F5; border-color: #E4E4E7; color: #111114; }
.title, .card-title { color: #111114; }
.subtitle, .card-label { color: #52525B; }
.card { background: #FFFFFF; border-color: #E4E4E7; box-shadow: 0 1px 2px rgba(0,0,0,0.04); }
.card-sub { background: #F8F8FA; border-color: #E4E4E7; }
.seg-control { background: #FFFFFF; border-color: #E4E4E7; }
.seg { color: #52525B; }
.seg.on { background: #111114; color: #FFFFFF; }
.icon-btn { background: #FFFFFF; border-color: #E4E4E7; color: #52525B; }
.btn-primary { background: #111114; color: #C6F135; }
.input-box { background: #F8F8FA; border-color: #D4D4D8; }
.bar-track { background: #E4E4E7; }
.p-volt { background: #ECFCCB; color: #365314; }
.p-green { background: #DCFCE7; color: #166534; }
.p-rose { background: #FFE4E6; color: #BE123C; }
.p-blue { background: #E0F2FE; color: #0369A1; }
"""

s2_light = s2.replace(
    "</style>",
    f"{LIGHT_OVERRIDE_CSS}</style>"
).replace(
    f'<div class="theme-opt on">{ICONS["moon"]} Koyu</div>\n        <div class="theme-opt">{ICONS["sun"]} Açık</div>',
    f'<div class="theme-opt">{ICONS["moon"]} Koyu</div>\n        <div class="theme-opt on">{ICONS["sun"]} Açık</div>'
).replace(
    'stroke="#27272F"', 'stroke="#E4E4E7"'
).replace(
    'stroke="#C6F135"', 'stroke="#4D7C0F"'
).replace(
    'fill="#FAFAFA"', 'fill="#111114"'
).replace(
    'background:#C6F135;', 'background:#4D7C0F;'
).replace(
    'background:#261519; color:#FDA4AF;', 'background:#FFE4E6; color:#BE123C;'
).replace(
    'background:#10212B; color:#38BDF8;', 'background:#E0F2FE; color:#0369A1;'
).replace(
    'color:#C6F135;', 'color:#3F6212;'
).replace(
    'color:#FAFAFA;', 'color:#111114;'
).replace(
    'border-top:1px solid #26262E;', 'border-top:1px solid #E4E4E7;'
).replace(
    'border-bottom:1px solid #24242B;', 'border-bottom:1px solid #E4E4E7;'
)

SCREENS = [
    ("ui_01_onboarding_profile", s1),
    ("ui_02_dashboard_cockpit", s2),
    ("ui_02_dashboard_light", s2_light),
    ("ui_03_gymfit_1rm_substitute", s3),
    ("ui_04_pantry_rag_recipes", s4),
    ("ui_05_ilp_shopping_cart", s5),
    ("ui_06_supplements_analytics", s6),
]

for name, html in SCREENS:
    hpath = os.path.join(HTML_DIR, f"{name}.html")
    ppath = os.path.join(OUT_DIR, f"{name}.png")
    with open(hpath, "w", encoding="utf-8") as f:
        f.write(html)
    cmd = [
        CHROME_PATH, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--force-device-scale-factor=2", "--window-size=1440,900",
        f"--screenshot={ppath}", f"file:///{hpath.replace(os.sep, '/')}"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"ERROR {name}: {res.stderr}")
    else:
        print(f"OK {name}.png ({os.path.getsize(ppath)//1024} KB)")
