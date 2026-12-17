"""
MOVA — 7 Zengin Ticari Ürün Ekranı (Lüks Mor & Mat Karbon Tasarım Sistemi + Açık Tema)
Özellikler:
  - Marka: Mova • Palet: Derin Mor (#6D28D9 / #8B5CF6) + Mat Karbon (#0B0A0F / #14121A) + Şampanya Altın
  - Otomatik Koyu (Dark) varsayılan + sol menüde tek tıkla Açık (Light) tema anahtarı
  - Profil fotoğrafı + Before/After gelişim fotoğrafları galerisi
  - Gerçek çift kareli fotoğraflı hareket rehberi + 1RM eğrisi + Program süresi ilerleme çubuğu
  - Gerçek yemek fotoğraflı tarif kartları
  - Tikli günlük takviyeler + aynı ekranda bugün kullanılmayan takviyeler listesi
"""

import os
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DIR = os.path.abspath("design/mockups")
HTML_DIR = os.path.abspath("design/mockups_html")
ASSETS_DIR = os.path.abspath("design/assets")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)


def asset(filename):
    p = os.path.join(ASSETS_DIR, filename).replace("\\", "/")
    return f"file:///{p}"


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
    "swap": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 3 4 4-4 4"/><path d="M20 7H4"/><path d="m8 21-4-4 4-4"/><path d="M4 17h16"/></svg>',
    "search": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>',
    "check": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
    "bell": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>',
    "trend": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>',
    "clock": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "camera": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></svg>',
    "lock": '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>',
    "calendar": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="4" rx="2"/><line x1="16" x2="16" y1="2" y2="6"/><line x1="8" x2="8" y1="2" y2="6"/><line x1="3" x2="21" y1="10" y2="10"/></svg>',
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
  background: #0B0A0F; color: #F5F2F3;
  font-feature-settings: "cv02", "cv03", "cv04", "cv11";
  display: flex;
}
.tnum { font-variant-numeric: tabular-nums; }

/* Sidebar — rich warm obsidian with subtle depth */
.sidebar {
  width: 246px; background: #110F16;
  border-right: 1px solid #252030;
  padding: 24px 16px; display: flex; flex-direction: column; flex-shrink: 0;
}
.brand { display: flex; align-items: center; gap: 11px; padding: 0 8px 24px; }
.logo-mark {
  width: 36px; height: 36px; border-radius: 10px;
  background: linear-gradient(155deg, #7C3AED 0%, #4C1D95 100%);
  color: #FFF; border: 1px solid rgba(196, 181, 253, 0.25);
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-size: 16.5px; letter-spacing: -0.5px;
  box-shadow: 0 4px 14px rgba(109, 40, 217, 0.35);
}
.brand-txt { font-size: 16.5px; font-weight: 800; letter-spacing: -0.4px; color: #FAF7F8; }
.brand-sub { font-size: 11px; color: #867D99; font-weight: 500; }

.nav-sec {
  font-size: 10.5px; font-weight: 600; color: #69607A;
  text-transform: uppercase; letter-spacing: 0.9px; padding: 10px 10px 7px;
}
.nav-item {
  display: flex; align-items: center; gap: 11px;
  padding: 10px 12px; border-radius: 10px; margin-bottom: 3px;
  font-size: 13.5px; font-weight: 500; color: #9F96B3;
  border: 1px solid transparent;
}
.nav-item.active {
  background: #201533; color: #DDD6FE; font-weight: 700;
  border-color: #4C2A85;
  box-shadow: inset 0 1px 0 rgba(221, 214, 254, 0.08);
}
.nav-item.active svg { stroke: #C4B5FD; }

.theme-toggle {
  margin-top: auto; margin-bottom: 14px;
  background: #191621; border: 1px solid #292334;
  border-radius: 10px; padding: 3px;
  display: grid; grid-template-columns: 1fr 1fr; gap: 3px;
}
.theme-opt {
  display: flex; align-items: center; justify-content: center; gap: 5px;
  padding: 6px 8px; border-radius: 7px; font-size: 11.5px; font-weight: 600; color: #766D87;
}
.theme-opt.on { background: #2A2336; color: #FAF7F8; box-shadow: 0 1px 3px rgba(0,0,0,0.3); }

.sidebar-footer {
  border-top: 1px solid #252030; padding-top: 14px;
  display: flex; align-items: center; gap: 11px; padding-left: 4px;
}
.avatar-img {
  width: 38px; height: 38px; border-radius: 50%; object-fit: cover;
  border: 2px solid #6D28D9; flex-shrink: 0;
}

/* Main Workspace */
.main {
  flex: 1; padding: 26px 34px; display: flex; flex-direction: column; gap: 18px; overflow: hidden;
}
.topbar { display: flex; align-items: center; justify-content: space-between; }
.title { font-size: 24px; font-weight: 700; letter-spacing: -0.6px; color: #FAF7F8; }
.subtitle { font-size: 13px; color: #9F96B3; margin-top: 3px; }
.top-actions { display: flex; align-items: center; gap: 10px; }

.seg-control {
  display: flex; background: #14121B; border: 1px solid #292334;
  border-radius: 10px; padding: 3px; gap: 2px;
}
.seg { padding: 6px 13px; border-radius: 7px; font-size: 12.5px; font-weight: 600; color: #9F96B3; }
.seg.on { background: #FAF7F8; color: #0B0A0F; }

.icon-btn {
  width: 38px; height: 38px; border-radius: 10px;
  background: #14121B; border: 1px solid #292334;
  display: flex; align-items: center; justify-content: center; color: #9F96B3;
}
.btn-primary {
  background: linear-gradient(180deg, #7C3AED 0%, #6D28D9 100%);
  color: #FFFFFF; border: 1px solid rgba(221, 214, 254, 0.22);
  padding: 10px 16px; border-radius: 10px; font-size: 13px; font-weight: 600;
  display: inline-flex; align-items: center; gap: 7px;
  box-shadow: 0 4px 14px rgba(109, 40, 217, 0.30);
}
.btn-secondary {
  background: #1D1926; color: #F5F2F3; border: 1px solid #332C42;
  padding: 9px 14px; border-radius: 10px; font-size: 12.5px; font-weight: 600;
  display: inline-flex; align-items: center; gap: 6px;
}

/* Tactile Elevated Cards (Not Flat!) */
.card {
  background: linear-gradient(180deg, #17141E 0%, #131119 100%);
  border: 1px solid #2A2436;
  border-radius: 16px; padding: 19px 21px;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04), 0 8px 24px rgba(0, 0, 0, 0.28);
}
.card-wine {
  background: linear-gradient(155deg, #221638 0%, #15121E 100%);
  border: 1px solid #4E2C8A;
  border-radius: 16px; padding: 19px 21px;
  box-shadow: inset 0 1px 0 rgba(221, 214, 254, 0.08), 0 10px 26px rgba(0, 0, 0, 0.32);
}
.card-sub {
  background: #1C1824; border: 1px solid #2E283B;
  border-radius: 12px; padding: 12px 14px;
}
.card-head {
  display: flex; align-items: center; justify-content: space-between; margin-bottom: 13px;
}
.card-label {
  font-size: 13px; font-weight: 600; color: #9F96B3;
  display: flex; align-items: center; gap: 7px;
}
.card-title { font-size: 15px; font-weight: 700; color: #FAF7F8; letter-spacing: -0.2px; }

/* Pills */
.pill {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 11.5px; font-weight: 600; padding: 4px 10px; border-radius: 999px;
}
.p-bordo { background: #24173B; color: #DDD6FE; border: 1px solid #543094; }
.p-gold { background: #292112; color: #FDE047; border: 1px solid #4F3E18; }
.p-green { background: #10261F; color: #34D399; border: 1px solid #1C4537; }
.p-blue { background: #10222E; color: #38BDF8; border: 1px solid #1B3E52; }
.p-muted { background: #201B2B; color: #B2A9C4; border: 1px solid #312A3E; }

.grid { display: grid; gap: 16px; }
.g-2 { grid-template-columns: 1fr 1fr; }
.g-3 { grid-template-columns: 1fr 1fr 1fr; }
.bar-track { height: 7px; border-radius: 999px; background: #2A2436; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; }

table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
th {
  text-align: left; color: #817894; font-weight: 600; padding: 7px 9px;
  border-bottom: 1px solid #292334; font-size: 11px; text-transform: uppercase; letter-spacing: 0.5px;
}
td { padding: 9px 9px; border-bottom: 1px solid #211C2B; color: #EAE4E7; vertical-align: middle; }
tr:last-child td { border-bottom: none; }

.input-box {
  display: flex; align-items: center; gap: 10px;
  background: #1C1824; border: 1.5px solid #332C42;
  border-radius: 12px; padding: 9px 12px 9px 14px;
}

/* Tactile Checkboxes */
.chk-on {
  width: 21px; height: 21px; border-radius: 6px;
  background: #7C3AED; color: #FFF; border: 1px solid #A78BFA;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.chk-off {
  width: 21px; height: 21px; border-radius: 6px;
  background: #15121C; border: 1.8px solid #493F5C; flex-shrink: 0;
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
      <div class="nav-sec" style="margin-top:10px;">Hesap</div>
      <div class="{p_cls}">{ICONS['user']} Profil &amp; Gelişim</div>
      <div class="theme-toggle">
        <div class="theme-opt on">{ICONS['moon']} Koyu</div>
        <div class="theme-opt">{ICONS['sun']} Açık</div>
      </div>
      <div class="sidebar-footer">
        <img class="avatar-img" src="{asset('avatar_elif.png')}" alt="Elif"/>
        <div>
          <div style="font-size:13px; font-weight:700; color:#FAF7F8;">Elif Kavak</div>
          <div style="font-size:11.5px; color:#867D99;">Kas Kazanımı • 59,5 kg</div>
        </div>
      </div>
    </aside>"""


def page(active, inner):
    return f"""<!DOCTYPE html><html lang="tr"><head><meta charset="UTF-8"><style>{BASE_CSS}</style></head>
<body>{sidebar(active)}<main class="main">{inner}</main></body></html>"""


# ==============================================================================
# SCREEN 1: PROFIL (GERCEK AVATAR + BEFORE/AFTER GELISIM FOTOGRAFLARI + ALERJEN)
# ==============================================================================
s1 = page("profile", f"""
  <div class="topbar">
    <div style="display:flex; align-items:center; gap:16px;">
      <div style="position:relative;">
        <img src="{asset('avatar_elif.png')}" style="width:58px; height:58px; border-radius:50%; object-fit:cover; border:2.5px solid #7C3AED;"/>
        <div style="position:absolute; right:-2px; bottom:-2px; width:22px; height:22px; border-radius:50%; background:#6D28D9; border:2px solid #0B0A0F; color:#FFF; display:flex; align-items:center; justify-content:center;">{ICONS['camera']}</div>
      </div>
      <div>
        <div class="title">Elif Kavak — Profil &amp; Fiziksel Gelişim</div>
        <div class="subtitle">Ölçülerin, beslenme kısıtların ve yalnızca cihazında saklanan özel gelişim fotoğrafların.</div>
      </div>
    </div>
    <div class="top-actions">
      <span class="pill p-green">{ICONS['shield']} Alerjen Koruması Açık</span>
      <div class="btn-primary">Değişiklikleri Kaydet</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.25fr 1fr; flex: 1;">
    <!-- Left: Biometrics, Goal & Allergens -->
    <div class="card" style="display:flex; flex-direction:column; gap:16px;">
      <div class="card-title">Biyometrik Ölçüler ve Günlük Hedefler</div>
      <div class="grid" style="grid-template-columns: repeat(4, 1fr); gap:10px;">
        <div class="card-sub">
          <div style="font-size:11px; color:#867D99;">Boy</div>
          <div class="tnum" style="font-size:19px; font-weight:700; margin-top:3px;">168 <span style="font-size:12px; color:#867D99;">cm</span></div>
        </div>
        <div class="card-sub">
          <div style="font-size:11px; color:#867D99;">Güncel Kilo</div>
          <div class="tnum" style="font-size:19px; font-weight:700; margin-top:3px;">59,5 <span style="font-size:12px; color:#867D99;">kg</span></div>
        </div>
        <div class="card-sub">
          <div style="font-size:11px; color:#867D99;">BMR / TDEE</div>
          <div class="tnum" style="font-size:16px; font-weight:700; margin-top:5px;">1374 / 2130</div>
        </div>
        <div class="card-sub" style="border-color:#543094; background:#211536;">
          <div style="font-size:11px; color:#DDD6FE;">Günlük Kota</div>
          <div class="tnum" style="font-size:19px; font-weight:800; color:#FFF; margin-top:3px;">2.380 <span style="font-size:11px; color:#DDD6FE;">kcal</span></div>
        </div>
      </div>

      <div>
        <div style="font-size:12.5px; font-weight:600; color:#9F96B3; margin-bottom:9px;">Fizyolojik Hedef</div>
        <div class="grid g-3" style="gap:10px;">
          <div style="background:#24173B; border:1.5px solid #8B5CF6; border-radius:12px; padding:12px;">
            <div style="font-size:13px; font-weight:700; color:#FFF;">Kas Kazanımı</div>
            <div style="font-size:11.5px; color:#EDE9FE; margin-top:4px;">+250 kcal • 119 g Protein<br>4 Gün Üst/Alt Salon</div>
          </div>
          <div class="card-sub">
            <div style="font-size:13px; font-weight:600;">Yağ Yakımı</div>
            <div style="font-size:11.5px; color:#867D99; margin-top:4px;">-400 kcal • 130 g Protein<br>Definasyon temposu</div>
          </div>
          <div class="card-sub">
            <div style="font-size:13px; font-weight:600;">Form Koruma</div>
            <div style="font-size:11.5px; color:#867D99; margin-top:4px;">TDEE dengesi<br>Sürdürülebilir rutin</div>
          </div>
        </div>
      </div>

      <div>
        <div style="font-size:12.5px; font-weight:600; color:#9F96B3; margin-bottom:9px;">Alerjen Kalkanı (Sıfır İhlal Ön Filtresi)</div>
        <div style="display:flex; flex-wrap:wrap; gap:8px;">
          <span class="pill p-bordo" style="padding:7px 12px; font-size:12px;">{ICONS['x']} Laktoz / Süt Ürünleri</span>
          <span class="pill p-bordo" style="padding:7px 12px; font-size:12px;">{ICONS['x']} Yer Fıstığı &amp; Kuruyemiş</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Gluten</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Yumurta</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Susam</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Deniz Ürünleri</span>
          <span class="pill p-muted" style="padding:7px 12px; font-size:12px;">+ Soya</span>
        </div>
      </div>

      <div class="grid g-2" style="gap:10px; margin-top:auto;">
        <div style="background:#10261F; border:1px solid #1C4537; border-radius:12px; padding:12px 14px; display:flex; justify-content:space-between; align-items:center;">
          <div><div style="font-size:11px; color:#6EE7B7;">Sana Uygun Tarifler</div><div class="tnum" style="font-size:20px; font-weight:800; color:#34D399;">1.064 / 3.320</div></div>
          <span class="pill p-green">Güvenli</span>
        </div>
        <div class="card-sub" style="display:flex; justify-content:space-between; align-items:center;">
          <div><div style="font-size:11px; color:#867D99;">Haftalık Mutfak Bütçesi</div><div class="tnum" style="font-size:20px; font-weight:800;">550 ₺</div></div>
          <span class="pill p-muted">Düzenle</span>
        </div>
      </div>
    </div>

    <!-- Right: BEFORE / AFTER PROGRESS PHOTOS GALLERY -->
    <div class="card-wine" style="display:flex; flex-direction:column; gap:14px;">
      <div class="card-head" style="margin-bottom:0;">
        <div>
          <div class="card-title">Fiziksel Gelişim (Önce / Sonra)</div>
          <div style="font-size:12px; color:#9F96B3; margin-top:2px;">10 haftalık kas kazanımı dönüşüm takibi</div>
        </div>
        <div class="btn-primary" style="padding:7px 12px; font-size:12px;">{ICONS['camera']} Fotoğraf Ekle</div>
      </div>

      <div class="grid g-2" style="gap:12px; flex:1;">
        <!-- BEFORE -->
        <div style="position:relative; border-radius:14px; overflow:hidden; border:1px solid #382E4A; background:#0F0C0E;">
          <img src="{asset('progress_before.png')}" style="width:100%; height:100%; object-fit:cover; object-position:top center;"/>
          <div style="position:absolute; top:10px; left:10px; background:rgba(13,11,12,0.82); border:1px solid rgba(255,255,255,0.14); padding:4px 10px; border-radius:999px; font-size:11px; font-weight:700; color:#E4E4E7;">ÖNCE • Başlangıç</div>
          <div style="position:absolute; inset:auto 0 0 0; background:linear-gradient(0deg, rgba(13,11,12,0.92) 0%, transparent 100%); padding:28px 14px 12px;">
            <div class="tnum" style="font-size:15px; font-weight:800;">56,8 kg</div>
            <div style="font-size:11.5px; color:#C1B8D4;">12 Ekim 2026 • 1. Hafta</div>
          </div>
        </div>
        <!-- AFTER -->
        <div style="position:relative; border-radius:14px; overflow:hidden; border:1.5px solid #7C3AED; background:#0F0C0E;">
          <img src="{asset('progress_after.png')}" style="width:100%; height:100%; object-fit:cover; object-position:top center;"/>
          <div style="position:absolute; top:10px; left:10px; background:#6D28D9; padding:4px 10px; border-radius:999px; font-size:11px; font-weight:700; color:#FFF;">SONRA • Güncel</div>
          <div style="position:absolute; inset:auto 0 0 0; background:linear-gradient(0deg, rgba(13,11,12,0.94) 0%, transparent 100%); padding:28px 14px 12px;">
            <div class="tnum" style="font-size:15px; font-weight:800; color:#FFF;">59,5 kg <span style="font-size:12px; color:#34D399;">(+2,7 kg)</span></div>
            <div style="font-size:11.5px; color:#EDE9FE;">17 Aralık 2026 • 10. Hafta</div>
          </div>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:8px;" class="tnum">
        <div class="card-sub" style="padding:9px 11px; text-align:center;">
          <div style="font-size:10.5px; color:#867D99;">Kilo Değişimi</div>
          <div style="font-size:14px; font-weight:800; color:#34D399; margin-top:2px;">+2,7 kg</div>
        </div>
        <div class="card-sub" style="padding:9px 11px; text-align:center;">
          <div style="font-size:10.5px; color:#867D99;">Bench 1RM Artışı</div>
          <div style="font-size:14px; font-weight:800; color:#FDE047; margin-top:2px;">+9,8 kg</div>
        </div>
        <div class="card-sub" style="padding:9px 11px; text-align:center;">
          <div style="font-size:10.5px; color:#867D99;">Tamamlanan</div>
          <div style="font-size:14px; font-weight:800; color:#DDD6FE; margin-top:2px;">38 Antrenman</div>
        </div>
      </div>

      <div style="display:flex; align-items:center; justify-content:space-between; font-size:11.5px; color:#9F96B3; background:rgba(13,11,12,0.55); border:1px solid #2D243D; border-radius:10px; padding:8px 12px;">
        <span style="display:inline-flex; align-items:center; gap:6px; color:#D2CAE3;">{ICONS['lock']} Gelişim fotoğrafların yalnızca kendi cihazında şifreli tutulur.</span>
        <span style="color:#DDD6FE; font-weight:600;">Tüm Tarihler (6)</span>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 2: BUGUN (BORDO KOKPIT — DARK DEFAULT + LIGHT VARIANT)
# ==============================================================================
s2 = page("dash", f"""
  <div class="topbar">
    <div>
      <div class="title">İyi akşamlar, Elif</div>
      <div class="subtitle">Perşembe, 17 Aralık • Üst Vücut A tamamlandı, akşam beslenme hedefin güncellendi.</div>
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
    <div class="card-wine" style="display:flex; align-items:center; gap:20px;">
      <svg width="136" height="136" viewBox="0 0 150 150" style="flex-shrink:0;">
        <circle cx="75" cy="75" r="60" stroke="#281F3D" stroke-width="11" fill="none"/>
        <circle cx="75" cy="75" r="60" stroke="#8B5CF6" stroke-width="11" fill="none"
                stroke-dasharray="377" stroke-dashoffset="118" stroke-linecap="round" transform="rotate(-90 75 75)"/>
        <text x="75" y="72" text-anchor="middle" fill="#FAF7F8" font-size="25" font-weight="800" font-family="Inter">905</text>
        <text x="75" y="91" text-anchor="middle" fill="#C1B8D4" font-size="11" font-weight="600" font-family="Inter">kcal kaldı</text>
      </svg>
      <div style="flex:1; display:flex; flex-direction:column; gap:7px;">
        <div style="font-size:11px; font-weight:700; color:#DDD6FE; text-transform:uppercase; letter-spacing:0.7px;">Günlük Kalori Dengesi</div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#B2A9C4;">Temel Hedef</span><b>2.380 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#C4B5FD;">Antrenman</span><b style="color:#C4B5FD;">+465 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px; border-top:1px solid #382854; padding-top:6px;"><span style="color:#B2A9C4;">Toplam Kota</span><b>2.845 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#B2A9C4;">Alınan</span><b>1.940 kcal</b></div>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:4px;">
        <span class="card-label">{ICONS['flame']} Antrenman</span>
        <span class="pill p-bordo">Zorluk 8/10</span>
      </div>
      <div>
        <div class="tnum" style="font-size:30px; font-weight:800; letter-spacing:-0.8px;">+465 <span style="font-size:14px; font-weight:600; color:#867D99;">kcal</span></div>
        <div style="font-size:12.5px; color:#9F96B3; margin-top:4px;">Üst Vücut A • 55 dakika</div>
      </div>
      <div style="background:#231638; color:#EDE9FE; border:1px solid #4A2B80; border-radius:10px; padding:8px 11px; font-size:11.5px; font-weight:600;">
        Toparlanma için protein hedefin +16 g artırıldı.
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:4px;">
        <span class="card-label">{ICONS['droplet']} Su Takibi</span>
        <span class="pill p-blue">%79</span>
      </div>
      <div>
        <div class="tnum" style="font-size:28px; font-weight:800; letter-spacing:-0.8px;">2,75 <span style="font-size:14px; font-weight:600; color:#867D99;">/ 3,50 L</span></div>
        <div class="bar-track" style="margin-top:10px;"><div class="bar-fill" style="width:79%; background:#38BDF8;"></div></div>
      </div>
      <div style="display:flex; align-items:center; justify-content:space-between; background:#10222E; color:#38BDF8; border:1px solid #1B3E52; border-radius:10px; padding:8px 11px; font-size:11.5px; font-weight:600;">
        <span>Kreatin (+500 ml) dahil</span><span style="font-weight:800;">+250 ml</span>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:6px;"><span class="card-label">Makro Hedefleri</span></div>
      <div style="display:flex; flex-direction:column; gap:11px;">
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#9F96B3;">Protein</span><b>114 / 135 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:84%; background:#8B5CF6;"></div></div>
        </div>
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#9F96B3;">Karbonhidrat</span><b>228 / 345 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:66%; background:#EAB308;"></div></div>
        </div>
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#9F96B3;">Yağ</span><b>58 / 76 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:76%; background:#10B981;"></div></div>
        </div>
      </div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.32fr 1fr; flex: 1;">
    <div style="display:flex; flex-direction:column; gap:16px;">
      <div class="card">
        <div class="card-head">
          <span class="card-title">Hızlı Öğün Ekle</span>
          <span style="font-size:12px; color:#867D99;">Ne yediğini günlük dilde yaz, makroların anında işlensin</span>
        </div>
        <div class="input-box">
          <span style="color:#867D99; display:flex;">{ICONS['mic']}</span>
          <div style="flex:1; font-size:13.5px; font-weight:500;">180g ızgara tavuk göğsü, 1 tabak bulgur pilavı ve 1 ölçek whey</div>
          <div class="btn-primary" style="padding:8px 14px; font-size:12.5px;">Kaydet</div>
        </div>
        <div class="grid g-3" style="gap:10px; margin-top:12px;">
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Izgara Tavuk Göğsü</div>
            <div style="font-size:11.5px; color:#867D99; margin-top:2px;">180 g • 297 kcal</div>
            <div style="font-size:11.5px; color:#DDD6FE; font-weight:700; margin-top:5px;">55,8 g protein</div>
          </div>
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Bulgur Pilavı</div>
            <div style="font-size:11.5px; color:#867D99; margin-top:2px;">1 tabak • 240 kcal</div>
            <div style="font-size:11.5px; color:#FDE047; font-weight:600; margin-top:5px;">7,2 g protein</div>
          </div>
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Whey İzole</div>
            <div style="font-size:11.5px; color:#867D99; margin-top:2px;">1 ölçek • 118 kcal</div>
            <div style="font-size:11.5px; color:#34D399; font-weight:700; margin-top:5px;">25,0 g protein</div>
          </div>
        </div>
      </div>

      <!-- Tonight's Pantry Recipe Suggestion WITH REAL FOOD PHOTO -->
      <div class="card" style="flex:1; display:flex; align-items:center; gap:18px; padding:16px 20px;">
        <img src="{asset('food_tavuk_sote.png')}" style="width:128px; height:106px; border-radius:12px; object-fit:cover; border:1px solid #352D45; flex-shrink:0;"/>
        <div style="flex:1; display:flex; flex-direction:column; gap:6px;">
          <div style="display:flex; align-items:center; gap:8px;">
            <span class="pill p-green">{ICONS['shield']} Laktozsuz &amp; Fıstıksız</span>
            <span class="pill p-bordo">Dolabındakilerle %94 uyumlu</span>
          </div>
          <div style="font-size:16px; font-weight:700;">Akşam Önerisi: Tavuklu Sebzeli Sote &amp; Pilav</div>
          <div style="font-size:12px; color:#9F96B3;">25 dk • 540 kcal • 44 g protein • Kalan makrona tam uyuyor, sadece 1 eksik.</div>
        </div>
        <div style="display:flex; flex-direction:column; align-items:flex-end; gap:7px; flex-shrink:0;">
          <div class="btn-primary">Tarife Git {ICONS['arrow']}</div>
          <span style="font-size:11.5px; color:#34D399; font-weight:600;">Bu hafta 148 ₺ tasarruf</span>
        </div>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column;">
      <div class="card-head">
        <span class="card-title">Bugünün Günlüğü</span>
        <span style="font-size:12px; font-weight:600; color:#DDD6FE;">Tümünü Gör</span>
      </div>
      <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #252030;">
          <div><div style="font-size:13.5px; font-weight:600;">Yulaf, 3 Yumurta ve Muz</div><div style="font-size:12px; color:#867D99;">Kahvaltı • 08:30</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">540 kcal</div><div style="font-size:11.5px; color:#9F96B3;">32 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #252030;">
          <div><div style="font-size:13.5px; font-weight:600;">Mercimek Çorbası &amp; Pirinç Pilavı</div><div style="font-size:12px; color:#867D99;">Öğle Yemeği • 13:15 • Ev tarifi</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">620 kcal</div><div style="font-size:11.5px; color:#9F96B3;">24 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #252030;">
          <div><div style="font-size:13.5px; font-weight:600; color:#DDD6FE;">Üst Vücut A Antrenmanı</div><div style="font-size:12px; color:#867D99;">17:45 • Yeni Bench 1RM: 68,3 kg</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700; color:#C4B5FD;">+465 kcal</div><div style="font-size:11.5px; color:#9F96B3;">14.820 kg hacim</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #252030;">
          <div><div style="font-size:13.5px; font-weight:600;">Kreatin (5 g) + Whey İzole</div><div style="font-size:12px; color:#867D99;">Takviye • 18:50 • Su hedefi +500 ml</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">118 kcal</div><div style="font-size:11.5px; color:#34D399;">+25 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0 0;">
          <div><div style="font-size:13.5px; font-weight:600;">Izgara Tavuk &amp; Bulgur Pilavı</div><div style="font-size:12px; color:#867D99;">Akşam • 20:10</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">537 kcal</div><div style="font-size:11.5px; color:#9F96B3;">63 g protein</div></div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 3: ANTRENMAN (GERCEK FOTOGRAFLI HAREKET REHBERI + 1RM + PROGRAM SURESI BAR!)
# ==============================================================================
s3 = page("gym", f"""
  <div class="topbar">
    <div>
      <div class="title">Üst Vücut A — Kuvvet &amp; Hipertrofi</div>
      <div class="subtitle">Fotoğraflı form rehberi, 1RM kuvvet analitiği ve ekipman doluysa tek tıkla hareket değişimi.</div>
    </div>
    <div class="top-actions">
      <div class="btn-secondary">{ICONS['sliders']} Programı Düzenle</div>
      <div class="btn-primary">{ICONS['check']} Antrenmanı Bitir (+465 kcal)</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.38fr 1fr; flex: 1;">
    <!-- Left Column: Exercises with REAL photos + 1RM Curve + Program Duration Progress Bar -->
    <div style="display:flex; flex-direction:column; gap:14px;">
      <div class="card" style="padding:15px 18px;">
        <div class="card-head" style="margin-bottom:8px;">
          <span class="card-title">Bugünkü Hareketler</span>
          <span class="pill p-green">{ICONS['trend']} Haftalık Hacim: 14.820 kg (+%6,4)</span>
        </div>
        <table class="tnum">
          <thead><tr><th>Hareket &amp; Form</th><th>Set × Tekrar</th><th>Ağırlık</th><th>1RM</th><th>Durum</th></tr></thead>
          <tbody>
            <tr style="background:#221638;">
              <td>
                <div style="display:flex; align-items:center; gap:10px;">
                  <img src="{asset('ex_bench_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1.5px solid #7C3AED;"/>
                  <div><b>Barbell Bench Press</b><br><span style="font-size:11px; color:#DDD6FE;">Göğüs • Barbell • Seçili</span></div>
                </div>
              </td>
              <td>4 × 8</td>
              <td><b>55 kg</b></td>
              <td><span class="pill p-gold">68,3 kg</span></td>
              <td><span class="pill p-bordo">{ICONS['swap']} Alet Dolu</span></td>
            </tr>
            <tr>
              <td>
                <div style="display:flex; align-items:center; gap:10px;">
                  <img src="{asset('ex_incline_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1px solid #352D45;"/>
                  <div><b>Incline Dumbbell Press</b><br><span style="font-size:11px; color:#867D99;">Üst Göğüs • Dambıl</span></div>
                </div>
              </td>
              <td>3 × 10</td>
              <td><b>20 kg × 2</b></td>
              <td><span class="pill p-green">53,3 kg</span></td>
              <td><span class="pill p-green">{ICONS['check']} Tamam</span></td>
            </tr>
            <tr>
              <td>
                <div style="display:flex; align-items:center; gap:10px;">
                  <img src="{asset('ex_lat_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1px solid #352D45;"/>
                  <div><b>Wide-Grip Lat Pulldown</b><br><span style="font-size:11px; color:#867D99;">Sırt • Kablo</span></div>
                </div>
              </td>
              <td>4 × 10</td>
              <td><b>45 kg</b></td>
              <td><span class="pill p-muted">60,0 kg</span></td>
              <td><span class="pill p-green">{ICONS['check']} Tamam</span></td>
            </tr>
            <tr>
              <td>
                <div style="display:flex; align-items:center; gap:10px;">
                  <img src="{asset('ex_ohp_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1px solid #352D45;"/>
                  <div><b>Dumbbell Shoulder Press</b><br><span style="font-size:11px; color:#867D99;">Omuz • Dambıl</span></div>
                </div>
              </td>
              <td>3 × 10</td>
              <td><b>14 kg × 2</b></td>
              <td><span class="pill p-muted">37,3 kg</span></td>
              <td><span class="pill p-blue">Aktif Set</span></td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- 1RM Strength Progression -->
      <div class="card" style="padding:14px 18px; flex:1; display:flex; flex-direction:column;">
        <div class="card-head" style="margin-bottom:6px;">
          <span class="card-title">Bench Press 1RM Kuvvet Gelişimi (Son 6 Hafta)</span>
          <span class="pill p-gold">Gelecek hafta +2,5 kg önerisi</span>
        </div>
        <div style="display:flex; align-items:center; gap:16px; flex:1;">
          <svg width="460" height="132" viewBox="0 0 460 132" style="flex:1;">
            <defs>
              <linearGradient id="bordoFade" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.32"/>
                <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0.0"/>
              </linearGradient>
            </defs>
            <g stroke="#282233" stroke-width="1">
              <line x1="36" y1="18" x2="442" y2="18"/><line x1="36" y1="50" x2="442" y2="50"/>
              <line x1="36" y1="82" x2="442" y2="82"/><line x1="36" y1="112" x2="442" y2="112"/>
            </g>
            <g fill="#817894" font-size="10" font-family="Inter">
              <text x="2" y="22">70kg</text><text x="2" y="54">65kg</text><text x="2" y="86">60kg</text><text x="2" y="115">55kg</text>
              <text x="52" y="128">Hft 1</text><text x="128" y="128">Hft 2</text><text x="204" y="128">Hft 3</text>
              <text x="280" y="128">Hft 4</text><text x="356" y="128">Hft 5</text><text x="418" y="128" fill="#FAF7F8" font-weight="700">Bugün</text>
            </g>
            <path d="M 60,104 L 136,92 L 212,80 L 288,62 L 364,48 L 430,26 L 430,112 L 60,112 Z" fill="url(#bordoFade)"/>
            <polyline fill="none" stroke="#A78BFA" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"
                      points="60,104 136,92 212,80 288,62 364,48 430,26"/>
            <g fill="#0B0A0F" stroke="#A78BFA" stroke-width="2.4">
              <circle cx="60" cy="104" r="4"/><circle cx="136" cy="92" r="4"/><circle cx="212" cy="80" r="4"/>
              <circle cx="288" cy="62" r="4"/><circle cx="364" cy="48" r="4"/><circle cx="430" cy="26" r="5" fill="#FDE047" stroke="#7C3AED"/>
            </g>
          </svg>
          <div class="card-sub" style="width:162px; padding:10px 12px;">
            <div style="font-size:10.5px; color:#867D99; font-weight:600; text-transform:uppercase;">6 Haftalık Artış</div>
            <div class="tnum" style="font-size:21px; font-weight:800; color:#FDE047; margin:3px 0;">+9,8 kg</div>
            <div style="font-size:11px; color:#B2A9C4; line-height:1.45;">Son 2 haftada RPE ≤ 8 ile tamamlandı → <b>57,5 kg</b> hazır.</div>
          </div>
        </div>
      </div>

      <!-- NEW: PROGRAM DURATION & PROGRESS BAR -->
      <div class="card-wine" style="padding:13px 18px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
          <div style="display:flex; align-items:center; gap:8px;">
            <span style="color:#DDD6FE; display:flex;">{ICONS['calendar']}</span>
            <b style="font-size:13.5px;">Program Süreci: 4 Günlük Üst/Alt Hipertrofi</b>
            <span class="pill p-bordo">6. Hafta / 12 Hafta</span>
          </div>
          <span class="tnum" style="font-size:12.5px; font-weight:700; color:#FDE047;">%50 Tamamlandı • Bitişe 38 Gün</span>
        </div>
        <div class="bar-track" style="height:9px; background:#271E3B;">
          <div class="bar-fill" style="width:50%; background:linear-gradient(90deg, #6D28D9 0%, #8B5CF6 70%, #FDE047 100%);"></div>
        </div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:11.5px; color:#B2A9C4; margin-top:7px;">
          <span>Başlangıç: <b style="color:#FAF7F8;">02 Kas 2026</b> (45 gündür devam ediyor)</span>
          <span>Tamamlanan: <b style="color:#34D399;">24 / 48 Antrenman</b></span>
          <span>Hedef Bitiş: <b style="color:#FAF7F8;">24 Oca 2027</b></span>
        </div>
      </div>
    </div>

    <!-- Right Column: REAL 2-FRAME FORM PHOTOS & DETAILS + SMART SUBSTITUTION -->
    <div style="display:flex; flex-direction:column; gap:14px;">
      <div class="card" style="padding:16px 18px;">
        <div class="card-head" style="margin-bottom:10px;">
          <div>
            <div class="card-title">Barbell Bench Press — Form Rehberi</div>
            <div style="font-size:11.5px; color:#9F96B3;">Ana Kas: Göğüs • Yardımcı: Ön Omuz, Arka Kol</div>
          </div>
          <span class="pill p-muted">Orta Seviye</span>
        </div>
        <!-- 2-frame real form photos -->
        <div class="grid g-2" style="gap:10px; margin-bottom:11px;">
          <div style="position:relative; border-radius:10px; overflow:hidden; border:1px solid #352D45;">
            <img src="{asset('ex_bench_0.jpg')}" style="width:100%; height:132px; object-fit:cover;"/>
            <div style="position:absolute; bottom:6px; left:6px; background:rgba(13,11,12,0.86); padding:3px 8px; border-radius:6px; font-size:10.5px; font-weight:700; color:#FAF7F8;">1. Başlangıç Formu</div>
          </div>
          <div style="position:relative; border-radius:10px; overflow:hidden; border:1.5px solid #7C3AED;">
            <img src="{asset('ex_bench_1.jpg')}" style="width:100%; height:132px; object-fit:cover;"/>
            <div style="position:absolute; bottom:6px; left:6px; background:#6D28D9; padding:3px 8px; border-radius:6px; font-size:10.5px; font-weight:700; color:#FFF;">2. İniş / Kasılma</div>
          </div>
        </div>
        <div style="font-size:12px; color:#D2CAE3; line-height:1.55; display:flex; flex-direction:column; gap:4px;">
          <div><b style="color:#DDD6FE;">1.</b> Sehpaya sırt üstü uzan, kürek kemiklerini hafifçe geri sık ve barı omuz genişliğinin biraz dışında kavra.</div>
          <div><b style="color:#DDD6FE;">2.</b> Nefes alarak barı 2 saniyede kontrollü biçimde göğüs ortasına indir; dirsekleri ~45° açıda tut.</div>
          <div><b style="color:#DDD6FE;">3.</b> Nefes vererek barı güçlü ama kontrollü biçimde başlangıç noktasına it.</div>
        </div>
      </div>

      <!-- Smart Substitution -->
      <div class="card" style="padding:15px 18px; flex:1; display:flex; flex-direction:column; gap:10px;">
        <div class="card-head" style="margin-bottom:2px;">
          <span class="card-title">Alet Dolu mu? Hemen Değiştir</span>
          <span class="pill p-bordo">Aynı Kas Grubu</span>
        </div>
        <div style="background:#221536; border:1.5px solid #7C3AED; border-radius:12px; padding:11px 13px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <b style="font-size:13.5px;">Flat Dumbbell Bench Press</b>
            <div style="font-size:11.5px; color:#EDE9FE; margin-top:2px;">Dambıl • Önerilen: 22,5 kg × 2 • <b>%96 Uyum</b></div>
          </div>
          <div class="btn-primary" style="padding:6px 11px; font-size:11.5px;">{ICONS['swap']} Değiştir</div>
        </div>
        <div class="card-sub" style="padding:10px 13px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <b style="font-size:13px;">Machine Chest Press</b>
            <div style="font-size:11.5px; color:#867D99; margin-top:2px;">Makine • Kontrollü eklem yükü • %92 Uyum</div>
          </div>
          <div class="btn-secondary" style="padding:5px 11px; font-size:11.5px;">Seç</div>
        </div>
        <div class="card-sub" style="padding:10px 13px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <b style="font-size:13px;">Ağırlıklı Şınav (Ev / Ekipmansız)</b>
            <div style="font-size:11.5px; color:#867D99; margin-top:2px;">Vücut Ağırlığı • %87 Uyum</div>
          </div>
          <div class="btn-secondary" style="padding:5px 11px; font-size:11.5px;">Seç</div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 4: MUTFAGIM & GERCEK YEMEK FOTOGRAFLI AKILLI TARIFLER
# ==============================================================================
s4 = page("pantry", f"""
  <div class="topbar">
    <div>
      <div class="title">Mutfağım ve Akıllı Tarifler</div>
      <div class="subtitle">Evdeki malzemelerine, kalan makrona ve alerjen kısıtlarına göre seçilmiş Türk mutfağı tarifleri.</div>
    </div>
    <div class="top-actions">
      <span class="pill p-green">{ICONS['shield']} Laktozsuz &amp; Fıstıksız Filtre Açık</span>
      <div class="btn-primary">{ICONS['plus']} Malzeme Ekle</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 0.84fr 1.66fr; flex: 1;">
    <div class="card" style="display:flex; flex-direction:column; gap:15px;">
      <div class="card-head" style="margin-bottom:0;">
        <span class="card-title">Buzdolabımdakiler</span>
        <span class="pill p-bordo">9 Malzeme</span>
      </div>
      <div class="input-box" style="padding:9px 12px;">
        <span style="color:#867D99; display:flex;">{ICONS['search']}</span>
        <span style="font-size:12.5px; color:#867D99;">Malzeme ara veya ekle...</span>
      </div>
      <div style="display:flex; flex-wrap:wrap; gap:7px;">
        <span class="pill p-bordo" style="padding:6px 11px;">Tavuk Göğsü (500 g)</span>
        <span class="pill p-muted" style="padding:6px 11px;">Kuru Soğan</span>
        <span class="pill p-muted" style="padding:6px 11px;">Yeşil Biber</span>
        <span class="pill p-muted" style="padding:6px 11px;">Domates</span>
        <span class="pill p-muted" style="padding:6px 11px;">Pirinç</span>
        <span class="pill p-muted" style="padding:6px 11px;">Zeytinyağı</span>
        <span class="pill p-muted" style="padding:6px 11px;">Sarımsak</span>
        <span class="pill p-muted" style="padding:6px 11px;">Domates Salçası</span>
        <span class="pill p-muted" style="padding:6px 11px;">Yumurta (6 ad.)</span>
      </div>

      <div style="border-top:1px solid #252030; padding-top:14px; display:flex; flex-direction:column; gap:9px;">
        <div style="font-size:12px; font-weight:600; color:#9F96B3;">Tercihler</div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#9F96B3;">Öğün Türü</span><b>Ana Yemek</b>
        </div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#9F96B3;">Kalan Kalorine Uygun</span><b style="color:#DDD6FE;">En fazla 905 kcal</b>
        </div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#9F96B3;">Hazırlama Süresi</span><b>En fazla 35 dk</b>
        </div>
      </div>

      <div style="margin-top:auto;">
        <div class="btn-primary" style="width:100%; justify-content:center; padding:12px;">Tarifleri Yenile</div>
      </div>
    </div>

    <!-- Right: 3 Photo-Rich Recipe Cards -->
    <div style="display:flex; flex-direction:column; gap:14px;">
      <!-- Recipe 1 -->
      <div class="card-wine" style="padding:16px 18px; display:flex; gap:18px; align-items:stretch;">
        <img src="{asset('food_tavuk_sote.png')}" style="width:176px; height:158px; border-radius:12px; object-fit:cover; border:1px solid #4E2C8A; flex-shrink:0;"/>
        <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
              <div style="display:flex; align-items:center; gap:8px;">
                <b style="font-size:17px;">Tavuklu Sebzeli Sote &amp; Pirinç Pilavı</b>
                <span class="pill p-green">{ICONS['shield']} Güvenli</span>
              </div>
              <span class="pill p-bordo">%94 Uyumlu</span>
            </div>
            <div class="tnum" style="font-size:12.5px; color:#B2A9C4; display:flex; gap:14px; align-items:center;">
              <span style="display:inline-flex; align-items:center; gap:4px;">{ICONS['clock']} 25 dk</span>
              <span>540 kcal</span><b style="color:#FFF;">44 g protein</b><span>Kolay</span>
            </div>
          </div>
          <div style="display:flex; gap:10px; font-size:12px;">
            <div style="flex:1; background:#10261F; border:1px solid #1C4537; border-radius:9px; padding:7px 10px; color:#D1FAE5;">
              <b style="color:#34D399;">Evde Var (7/8):</b> tavuk göğsü, soğan, yeşil biber, domates, sarımsak, zeytinyağı, salça
            </div>
            <div style="width:155px; background:#231638; border:1px solid #4E2C8A; border-radius:9px; padding:7px 10px; color:#EDE9FE;">
              <b style="color:#C4B5FD;">Eksik (1):</b> kekik
            </div>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size:12px; color:#C1B8D4;">Kalan protein hedefinin tamamını karşılar.</span>
            <div style="display:flex; gap:8px;">
              <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Yapılışı Gör</div>
              <div class="btn-primary" style="padding:7px 13px; font-size:12px;">{ICONS['bag']} Eksiği Sepete Ekle</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Recipe 2 -->
      <div class="card" style="padding:16px 18px; display:flex; gap:18px; align-items:stretch;">
        <img src="{asset('food_tavuk_guvec.png')}" style="width:176px; height:146px; border-radius:12px; object-fit:cover; border:1px solid #312A3E; flex-shrink:0;"/>
        <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
              <div style="display:flex; align-items:center; gap:8px;">
                <b style="font-size:16px;">Fırında Sebzeli Tavuk Güveç</b>
                <span class="pill p-green">{ICONS['shield']} Güvenli</span>
              </div>
              <span class="pill p-muted">%89 Uyumlu</span>
            </div>
            <div class="tnum" style="font-size:12.5px; color:#9F96B3; display:flex; gap:14px;">
              <span>30 dk pişirme</span><span>485 kcal</span><b style="color:#FAF7F8;">41 g protein</b>
            </div>
          </div>
          <div style="display:flex; gap:10px; font-size:12px;">
            <div style="flex:1; background:#1C1824; border-radius:9px; padding:7px 10px; color:#D2CAE3;">
              <b style="color:#34D399;">Evde Var (6/8):</b> tavuk, soğan, domates, biber, sarımsak, zeytinyağı
            </div>
            <div style="width:155px; background:#1C1824; border-radius:9px; padding:7px 10px; color:#DDD6FE;">
              <b>Eksik (2):</b> patates, mantar
            </div>
          </div>
          <div style="display:flex; justify-content:flex-end; gap:8px;">
            <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Yapılışı Gör</div>
            <div class="btn-secondary" style="padding:7px 13px; font-size:12px; border-color:#7C3AED; color:#DDD6FE;">Eksikleri Sepete Ekle</div>
          </div>
        </div>
      </div>

      <!-- Recipe 3 -->
      <div class="card" style="padding:14px 18px; display:flex; gap:18px; align-items:center;">
        <img src="{asset('food_menemen.png')}" style="width:176px; height:102px; border-radius:12px; object-fit:cover; border:1px solid #312A3E; flex-shrink:0;"/>
        <div style="flex:1; display:flex; flex-direction:column; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; align-items:center; gap:8px;">
              <b style="font-size:16px;">Domatesli Biberli Protein Menemen</b>
              <span class="pill p-green">{ICONS['shield']} Güvenli</span>
            </div>
            <span class="pill p-blue">%86 Uyumlu</span>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size:12.5px; color:#34D399; font-weight:600;">Eksik malzeme yok — 12 dk'da hazır (390 kcal • 26 g protein).</span>
            <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Öğün Olarak Ekle {ICONS['arrow']}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 5: BUTCE DOSTU HAFTALIK ALISVERIS SEPETI (BORDO)
# ==============================================================================
s5 = page("cart", f"""
  <div class="topbar">
    <div>
      <div class="title">Haftalık Alışveriş Sepeti</div>
      <div class="subtitle">Evdeki malzemelerin düşüldü; 550 ₺ bütçen içinde en yüksek proteinli liste hazırlandı.</div>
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
            <td><div class="chk-off"></div></td>
            <td><b>Tavuk Göğsü Fileto (1 kg)</b><br><span style="font-size:11.5px; color:#34D399;">En verimli protein seçimi</span></td>
            <td><span class="pill p-bordo">Kasap</span></td>
            <td><b>230 g</b></td>
            <td style="text-align:right;"><b>185 ₺</b></td>
          </tr>
          <tr>
            <td><div class="chk-off"></div></td>
            <td><b>Kırmızı Mercimek (1 kg)</b><br><span style="font-size:11.5px; color:#867D99;">Bitkisel protein &amp; lif</span></td>
            <td><span class="pill p-muted">Bakliyat</span></td>
            <td><b>240 g</b></td>
            <td style="text-align:right;"><b>58 ₺</b></td>
          </tr>
          <tr>
            <td><div class="chk-off"></div></td>
            <td><b>Yulaf Ezmesi (1 kg)</b><br><span style="font-size:11.5px; color:#867D99;">Haftalık kahvaltı için</span></td>
            <td><span class="pill p-muted">Kuru Gıda</span></td>
            <td><b>130 g</b></td>
            <td style="text-align:right;"><b>64 ₺</b></td>
          </tr>
          <tr>
            <td><div class="chk-off"></div></td>
            <td><b>Köy Yumurtası (15'li)</b><br><span style="font-size:11.5px; color:#867D99;">Evdeki 6 adet düşüldü</span></td>
            <td><span class="pill p-blue">Kahvaltılık</span></td>
            <td><b>95 g</b></td>
            <td style="text-align:right;"><b>75 ₺</b></td>
          </tr>
          <tr>
            <td><div class="chk-on">{ICONS['check']}</div></td>
            <td><span style="text-decoration:line-through; color:#766D87;">Ispanak &amp; Mantar (750 g)</span></td>
            <td><span class="pill p-green">Manav</span></td>
            <td style="color:#766D87;">22 g</td>
            <td style="text-align:right; color:#766D87;">68 ₺</td>
          </tr>
          <tr>
            <td><div class="chk-on">{ICONS['check']}</div></td>
            <td><span style="text-decoration:line-through; color:#766D87;">Patates &amp; Mevsim Yeşilliği</span></td>
            <td><span class="pill p-green">Manav</span></td>
            <td style="color:#766D87;">14 g</td>
            <td style="text-align:right; color:#766D87;">42 ₺</td>
          </tr>
        </tbody>
      </table>

      <div style="margin-top:auto; background:#1C1824; border:1px solid #2E283B; border-radius:12px; padding:12px 15px; display:flex; justify-content:space-between; align-items:center;">
        <span style="font-size:12.5px; color:#D2CAE3;">Zeytinyağı, pirinç, salça ve soğan dolabında olduğu için listeden çıkarıldı.</span>
        <span class="pill p-green">-148 ₺ İsraf Önleme</span>
      </div>
    </div>

    <div style="display:flex; flex-direction:column; gap:16px;">
      <div class="card-wine">
        <div class="card-head">
          <span class="card-title">Bütçe ve Tasarruf Özeti</span>
          <span class="pill p-gold">%23,1 Tasarruf</span>
        </div>
        <div style="margin-bottom:15px;">
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px; margin-bottom:7px;">
            <span style="color:#C1B8D4;">Haftalık Bütçe Sınırın</span>
            <b style="color:#FAF7F8; font-size:15px;">550 ₺</b>
          </div>
          <div class="bar-track" style="height:9px; background:#281F3D;"><div class="bar-fill" style="width:89%; background:linear-gradient(90deg, #6D28D9, #8B5CF6);"></div></div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:11.5px; color:#9F96B3; margin-top:5px;">
            <span>Sepet Tutarı: 492 ₺</span><span>Kalan Bütçe: 58 ₺</span>
          </div>
        </div>

        <div class="grid g-2" style="gap:10px; margin-bottom:14px;">
          <div class="card-sub">
            <div style="font-size:11.5px; color:#867D99;">Standart Alışveriş</div>
            <div class="tnum" style="font-size:22px; font-weight:700; color:#867D99; text-decoration:line-through; margin-top:3px;">640 ₺</div>
          </div>
          <div style="background:#10261F; border:1px solid #1C4537; border-radius:12px; padding:12px 14px;">
            <div style="font-size:11.5px; color:#6EE7B7;">Akıllı Sepetin</div>
            <div class="tnum" style="font-size:24px; font-weight:800; color:#34D399; margin-top:3px;">492 ₺</div>
          </div>
        </div>

        <div class="card-sub tnum" style="display:flex; flex-direction:column; gap:7px; font-size:12.5px;">
          <div style="display:flex; justify-content:space-between;"><span style="color:#9F96B3;">Toplam Haftalık Protein</span><b style="color:#FAF7F8;">731 g (%100 Hedef)</b></div>
          <div style="display:flex; justify-content:space-between;"><span style="color:#9F96B3;">Gram Protein Maliyeti</span><b style="color:#34D399;">0,67 ₺ / g</b></div>
          <div style="display:flex; justify-content:space-between;"><span style="color:#9F96B3;">Alerjen Kontrolü</span><b style="color:#34D399;">Laktoz &amp; Fıstık Yok</b></div>
        </div>
      </div>

      <div class="card" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <div class="card-title" style="margin-bottom:8px;">Esnek Bütçe Güvencesi</div>
          <div style="font-size:12.5px; color:#9F96B3; line-height:1.6;">
            Bütçeni çok daha düşük bir sınıra çekersen (örneğin 300 ₺), uygulama hata vermek yerine en yüksek protein/fiyat oranına sahip alternatif listeyi otomatik olarak önerir.
          </div>
        </div>
        <div class="btn-secondary" style="justify-content:center; width:100%;">Alınanları Buzdolabıma Aktar {ICONS['arrow']}</div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 6: TIKLI GUNLUK TAKVIYELER + BUGUN KULLANILMAYANLAR + 7 GUNLUK ANALITIK
# ==============================================================================
s6 = page("supp", f"""
  <div class="topbar">
    <div>
      <div class="title">Günlük Takviyeler ve Haftalık İlerleme</div>
      <div class="subtitle">Bugün aldıklarını tek tıkla işaretle; kullanmadığın veya pasif takviyelerini aynı ekranda gör.</div>
    </div>
    <div class="top-actions">
      <span class="pill p-blue">{ICONS['droplet']} Kreatin: +500 ml Su Aktif</span>
      <div class="btn-primary">{ICONS['plus']} Yeni Takviye Ekle</div>
    </div>
  </div>

  <!-- Top Row: Checkable Today's Supplements + Unused Today Panel -->
  <div class="grid" style="grid-template-columns: 1.32fr 1fr;">
    <!-- Checkable Today List -->
    <div class="card" style="padding:16px 20px;">
      <div class="card-head" style="margin-bottom:10px;">
        <span class="card-title">Bugünün Takviye Listesi (Tikli Takip)</span>
        <span class="pill p-bordo">2 / 4 Tamamlandı</span>
      </div>
      <div style="display:flex; flex-direction:column; gap:9px;">
        <!-- Checked 1 -->
        <div style="display:flex; align-items:center; justify-content:space-between; background:#201433; border:1px solid #4C2B85; border-radius:11px; padding:10px 13px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="chk-on">{ICONS['check']}</div>
            <div>
              <div style="font-size:13.5px; font-weight:700;">Whey Protein İzole <span style="font-weight:500; color:#C1B8D4;">• 1 Ölçek (30 g)</span></div>
              <div style="font-size:11.5px; color:#34D399; margin-top:2px;">Protein sayacına +25 g otomatik eklendi • 18:50</div>
            </div>
          </div>
          <span class="pill p-green">Alındı</span>
        </div>

        <!-- Checked 2 -->
        <div style="display:flex; align-items:center; justify-content:space-between; background:#111F29; border:1px solid #1E3E52; border-radius:11px; padding:10px 13px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="chk-on">{ICONS['check']}</div>
            <div>
              <div style="font-size:13.5px; font-weight:700;">Kreatin Monohidrat <span style="font-weight:500; color:#BAE6FD;">• 5 g (18 Gün Seri)</span></div>
              <div style="font-size:11.5px; color:#38BDF8; margin-top:2px;">Su hedefin 3,0 L → 3,5 L (+500 ml) güncellendi • 18:50</div>
            </div>
          </div>
          <span class="pill p-blue">+500 ml</span>
        </div>

        <!-- Unchecked 3 -->
        <div style="display:flex; align-items:center; justify-content:space-between; background:#1B1723; border:1px solid #2B2438; border-radius:11px; padding:10px 13px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="chk-off"></div>
            <div>
              <div style="font-size:13.5px; font-weight:600;">Vitamin D3 + K2 <span style="font-weight:500; color:#867D99;">• 2000 IU</span></div>
              <div style="font-size:11.5px; color:#867D99; margin-top:2px;">Planlanan: Akşam yemeğiyle birlikte</div>
            </div>
          </div>
          <span class="pill p-gold">Bekliyor</span>
        </div>

        <!-- Unchecked 4 -->
        <div style="display:flex; align-items:center; justify-content:space-between; background:#1B1723; border:1px solid #2B2438; border-radius:11px; padding:10px 13px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="chk-off"></div>
            <div>
              <div style="font-size:13.5px; font-weight:600;">Magnezyum Glisinat <span style="font-weight:500; color:#867D99;">• 400 mg</span></div>
              <div style="font-size:11.5px; color:#867D99; margin-top:2px;">Planlanan: Uyku öncesi toparlanma (23:00)</div>
            </div>
          </div>
          <span class="pill p-muted">Akşam</span>
        </div>
      </div>
    </div>

    <!-- Right: UNUSED TODAY / INACTIVE SUPPLEMENTS -->
    <div class="card" style="padding:16px 20px; display:flex; flex-direction:column;">
      <div class="card-head" style="margin-bottom:10px;">
        <span class="card-title">Bugün Kullanılmayanlar</span>
        <span class="pill p-muted">3 Pasif / İsteğe Bağlı</span>
      </div>
      <div style="display:flex; flex-direction:column; gap:10px; flex:1;">
        <div class="card-sub" style="display:flex; justify-content:space-between; align-items:center;">
          <div>
            <div style="font-size:13px; font-weight:600; color:#D2CAE3;">Pre-Workout (Kafein + Sitrülin)</div>
            <div style="font-size:11.5px; color:#867D99; margin-top:2px;">Yalnızca ağır bacak günleri • Bugün alınmadı</div>
          </div>
          <div class="btn-secondary" style="padding:5px 10px; font-size:11px;">+ Ekle</div>
        </div>
        <div class="card-sub" style="display:flex; justify-content:space-between; align-items:center;">
          <div>
            <div style="font-size:13px; font-weight:600; color:#D2CAE3;">Elektrolit &amp; BCAA Karışımı</div>
            <div style="font-size:11.5px; color:#867D99; margin-top:2px;">Uzun kardiyo günleri • Bugün kullanılmadı</div>
          </div>
          <div class="btn-secondary" style="padding:5px 10px; font-size:11px;">+ Ekle</div>
        </div>
        <div class="card-sub" style="display:flex; justify-content:space-between; align-items:center; border-color:#482B7A;">
          <div>
            <div style="font-size:13px; font-weight:600; color:#DDD6FE;">Omega-3 Balık Yağı (1000 mg)</div>
            <div style="font-size:11.5px; color:#9F96B3; margin-top:2px;">Evde stok tükendi • Bugün kullanılmadı</div>
          </div>
          <span class="pill p-bordo">Sepete Ekle</span>
        </div>
        <div style="margin-top:auto; font-size:11.5px; color:#867D99; padding-top:6px; border-top:1px solid #252030;">
          Kullanmadığın takviyeler günlük makro ve su hesabına dahil edilmez; tek tıkla bugüne ekleyebilirsin.
        </div>
      </div>
    </div>
  </div>

  <!-- Bottom Row: 7-Day Calorie Adherence + Weekly Summary -->
  <div class="grid g-2" style="flex:1;">
    <div class="card" style="display:flex; flex-direction:column; padding:15px 20px;">
      <div class="card-head" style="margin-bottom:4px;">
        <span class="card-title">7 Günlük Kalori Uyumu</span>
        <span class="pill p-gold">Ort. Sapma: 38 kcal</span>
      </div>
      <svg width="100%" height="186" viewBox="0 0 540 186">
        <g stroke="#282233" stroke-width="1">
          <line x1="42" y1="18" x2="520" y2="18"/><line x1="42" y1="60" x2="520" y2="60"/>
          <line x1="42" y1="102" x2="520" y2="102"/><line x1="42" y1="144" x2="520" y2="144"/>
        </g>
        <g fill="#817894" font-size="10" font-family="Inter">
          <text x="2" y="22">3000</text><text x="2" y="64">2500</text><text x="2" y="106">2000</text><text x="2" y="148">1500</text>
        </g>
        <g font-family="Inter" font-size="11">
          <rect x="62" y="34" width="20" height="122" rx="5" fill="#2B2438"/><rect x="85" y="39" width="20" height="117" rx="5" fill="#7C3AED"/>
          <text x="83" y="174" text-anchor="middle" fill="#9F96B3">Pzt</text>
          <rect x="128" y="66" width="20" height="90" rx="5" fill="#2B2438"/><rect x="151" y="70" width="20" height="86" rx="5" fill="#7C3AED"/>
          <text x="149" y="174" text-anchor="middle" fill="#9F96B3">Sal</text>
          <rect x="194" y="28" width="20" height="128" rx="5" fill="#2B2438"/><rect x="217" y="33" width="20" height="123" rx="5" fill="#8B5CF6"/>
          <text x="215" y="174" text-anchor="middle" fill="#9F96B3">Çar</text>
          <rect x="260" y="66" width="20" height="90" rx="5" fill="#2B2438"/><rect x="283" y="62" width="20" height="94" rx="5" fill="#7C3AED"/>
          <text x="281" y="174" text-anchor="middle" fill="#9F96B3">Per</text>
          <rect x="326" y="32" width="20" height="124" rx="5" fill="#2B2438"/><rect x="349" y="36" width="20" height="120" rx="5" fill="#8B5CF6"/>
          <text x="347" y="174" text-anchor="middle" fill="#9F96B3">Cum</text>
          <rect x="392" y="42" width="20" height="114" rx="5" fill="#2B2438"/><rect x="415" y="46" width="20" height="110" rx="5" fill="#7C3AED"/>
          <text x="413" y="174" text-anchor="middle" fill="#9F96B3">Cmt</text>
          <rect x="458" y="30" width="20" height="126" rx="5" fill="#2B2438"/><rect x="481" y="60" width="20" height="96" rx="5" fill="#10B981"/>
          <text x="479" y="174" text-anchor="middle" fill="#FAF7F8" font-weight="700">Bugün</text>
        </g>
      </svg>
    </div>

    <div class="card" style="display:flex; flex-direction:column; gap:10px; padding:15px 20px;">
      <div class="card-head" style="margin-bottom:0;">
        <span class="card-title">Haftalık Performans Özeti</span>
        <span class="pill p-green">%93 Plan Uyumu</span>
      </div>
      <div class="grid g-2 tnum" style="gap:10px; flex:1;">
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:11.5px; color:#9F96B3;">Antrenman Hacmi</div>
          <div style="font-size:23px; font-weight:800;">14.820 <span style="font-size:12px; color:#867D99;">kg</span></div>
          <div style="font-size:11px; color:#DDD6FE; font-weight:600;">Geçen haftaya göre +%6,4</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:11.5px; color:#9F96B3;">Mutfak Tasarrufu</div>
          <div style="font-size:23px; font-weight:800; color:#34D399;">148 <span style="font-size:12px;">₺</span></div>
          <div style="font-size:11px; color:#9F96B3;">Akıllı sepet &amp; kiler planı</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:11.5px; color:#9F96B3;">Ortalama Protein</div>
          <div style="font-size:23px; font-weight:800;">126 <span style="font-size:12px; color:#867D99;">g / gün</span></div>
          <div style="font-size:11px; color:#34D399; font-weight:600;">Hedefin %98'i karşılandı</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:11.5px; color:#9F96B3;">Hidrasyon Ortalaması</div>
          <div style="font-size:23px; font-weight:800; color:#38BDF8;">3,42 <span style="font-size:12px;">L / gün</span></div>
          <div style="font-size:11px; color:#9F96B3;">18 günlük kreatin serisi</div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# LIGHT MODE VARIANT (WARM ALABASTER + LUXURY BURGUNDY)
# ==============================================================================
LIGHT_CSS = """
body { background: #F6F5FA; color: #14121B; }
.sidebar { background: #FFFFFF; border-right-color: #E4E0EE; }
.brand-txt, .title, .card-title { color: #14121B; }
.brand-sub, .nav-sec { color: #766D87; }
.nav-item { color: #554E66; }
.nav-item.active { background: #F5F3FF; color: #6D28D9; border-color: #EDE9FE; }
.nav-item.active svg { stroke: #7C3AED; }
.theme-toggle { background: #F1EEF7; border-color: #E1DCEB; }
.theme-opt { color: #766D87; }
.theme-opt.on { background: #FFFFFF; color: #14121B; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
.sidebar-footer { border-top-color: #E4E0EE; }
.subtitle, .card-label { color: #554E66; }
.card { background: #FFFFFF; border-color: #E4E0EE; box-shadow: 0 2px 10px rgba(22, 19, 21, 0.04); }
.card-wine { background: linear-gradient(155deg, #F8F6FF 0%, #FFFFFF 100%); border-color: #EDE9FE; box-shadow: 0 2px 12px rgba(109, 40, 217, 0.06); }
.card-sub { background: #F8F7FC; border-color: #E5E0F0; }
.seg-control { background: #FFFFFF; border-color: #E1DCEB; }
.seg { color: #554E66; }
.seg.on { background: #14121B; color: #FFFFFF; }
.icon-btn { background: #FFFFFF; border-color: #E1DCEB; color: #554E66; }
.input-box { background: #F8F7FC; border-color: #D6CFE6; }
.bar-track { background: #E9E5F2; }
.p-bordo { background: #EDE9FE; color: #6D28D9; border-color: #EDE9FE; }
.p-green { background: #DCFCE7; color: #166534; border-color: #BBF7D0; }
.p-blue { background: #E0F2FE; color: #0369A1; border-color: #BAE6FD; }
.p-gold { background: #FEF9C3; color: #854D0E; border-color: #FEF08A; }
"""

s2_light = (
    s2.replace("</style>", f"{LIGHT_CSS}</style>")
    .replace(
        f'<div class="theme-opt on">{ICONS["moon"]} Koyu</div>\n        <div class="theme-opt">{ICONS["sun"]} Açık</div>',
        f'<div class="theme-opt">{ICONS["moon"]} Koyu</div>\n        <div class="theme-opt on">{ICONS["sun"]} Açık</div>',
    )
    .replace('stroke="#281F3D"', 'stroke="#E5DFF5"')
    .replace('stroke="#8B5CF6"', 'stroke="#6D28D9"')
    .replace('fill="#FAF7F8"', 'fill="#14121B"')
    .replace('fill="#C1B8D4"', 'fill="#766D87"')
    .replace('color:#DDD6FE;', 'color:#6D28D9;')
    .replace('color:#C4B5FD;', 'color:#7C3AED;')
    .replace('color:#FAF7F8;', 'color:#14121B;')
    .replace('color:#B2A9C4;', 'color:#554E66;')
    .replace('color:#9F96B3;', 'color:#554E66;')
    .replace('color:#FDE047;', 'color:#B45309;')
    .replace('background:#231638; color:#EDE9FE; border:1px solid #4A2B80;', 'background:#F5F3FF; color:#6D28D9; border:1px solid #EDE9FE;')
    .replace('background:#10222E; color:#38BDF8; border:1px solid #1B3E52;', 'background:#F0F9FF; color:#0369A1; border:1px solid #BAE6FD;')
    .replace('border-top:1px solid #382854;', 'border-top:1px solid #E5DFF5;')
    .replace('border-bottom:1px solid #252030;', 'border-bottom:1px solid #E9E5F2;')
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
