"""
MOVA — 7 Zengin Ticari Ürün Ekranı (Lüks Bordo & Mat Karbon Tasarım Sistemi + Açık Tema)
Özellikler:
  - Marka: Mova • Palet: Derin Bordo (#9F1239 / #E11D48) + Sıcak Mat Karbon (#0D0B0C / #161315) + Şampanya Altın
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
  background: #0D0B0C; color: #F5F2F3;
  font-feature-settings: "cv02", "cv03", "cv04", "cv11";
  display: flex;
}
.tnum { font-variant-numeric: tabular-nums; }

/* Sidebar — rich warm obsidian with subtle depth */
.sidebar {
  width: 246px; background: #131012;
  border-right: 1px solid #262023;
  padding: 24px 16px; display: flex; flex-direction: column; flex-shrink: 0;
}
.brand { display: flex; align-items: center; gap: 11px; padding: 0 8px 24px; }
.logo-mark {
  width: 36px; height: 36px; border-radius: 10px;
  background: linear-gradient(155deg, #BE123C 0%, #881337 100%);
  color: #FFF; border: 1px solid rgba(251, 113, 133, 0.25);
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-size: 16.5px; letter-spacing: -0.5px;
  box-shadow: 0 4px 14px rgba(159, 18, 57, 0.35);
}
.brand-txt { font-size: 16.5px; font-weight: 800; letter-spacing: -0.4px; color: #FAF7F8; }
.brand-sub { font-size: 11px; color: #8C7D84; font-weight: 500; }

.nav-sec {
  font-size: 10.5px; font-weight: 600; color: #6B5E64;
  text-transform: uppercase; letter-spacing: 0.9px; padding: 10px 10px 7px;
}
.nav-item {
  display: flex; align-items: center; gap: 11px;
  padding: 10px 12px; border-radius: 10px; margin-bottom: 3px;
  font-size: 13.5px; font-weight: 500; color: #A6989F;
  border: 1px solid transparent;
}
.nav-item.active {
  background: #27131A; color: #FDA4AF; font-weight: 700;
  border-color: #4C1929;
  box-shadow: inset 0 1px 0 rgba(253, 164, 175, 0.08);
}
.nav-item.active svg { stroke: #FB7185; }

.theme-toggle {
  margin-top: auto; margin-bottom: 14px;
  background: #1A1618; border: 1px solid #2A2326;
  border-radius: 10px; padding: 3px;
  display: grid; grid-template-columns: 1fr 1fr; gap: 3px;
}
.theme-opt {
  display: flex; align-items: center; justify-content: center; gap: 5px;
  padding: 6px 8px; border-radius: 7px; font-size: 11.5px; font-weight: 600; color: #7C6E75;
}
.theme-opt.on { background: #2A2226; color: #FAF7F8; box-shadow: 0 1px 3px rgba(0,0,0,0.3); }

.sidebar-footer {
  border-top: 1px solid #262023; padding-top: 14px;
  display: flex; align-items: center; gap: 11px; padding-left: 4px;
}
.avatar-img {
  width: 38px; height: 38px; border-radius: 50%; object-fit: cover;
  border: 2px solid #9F1239; flex-shrink: 0;
}

/* Main Workspace */
.main {
  flex: 1; padding: 26px 34px; display: flex; flex-direction: column; gap: 18px; overflow: hidden;
}
.topbar { display: flex; align-items: center; justify-content: space-between; }
.title { font-size: 24px; font-weight: 700; letter-spacing: -0.6px; color: #FAF7F8; }
.subtitle { font-size: 13px; color: #A6989F; margin-top: 3px; }
.top-actions { display: flex; align-items: center; gap: 10px; }

.seg-control {
  display: flex; background: #161315; border: 1px solid #2A2326;
  border-radius: 10px; padding: 3px; gap: 2px;
}
.seg { padding: 6px 13px; border-radius: 7px; font-size: 12.5px; font-weight: 600; color: #A6989F; }
.seg.on { background: #FAF7F8; color: #0D0B0C; }

.icon-btn {
  width: 38px; height: 38px; border-radius: 10px;
  background: #161315; border: 1px solid #2A2326;
  display: flex; align-items: center; justify-content: center; color: #A6989F;
}
.btn-primary {
  background: linear-gradient(180deg, #BE123C 0%, #9F1239 100%);
  color: #FFFFFF; border: 1px solid rgba(253, 164, 175, 0.22);
  padding: 10px 16px; border-radius: 10px; font-size: 13px; font-weight: 600;
  display: inline-flex; align-items: center; gap: 7px;
  box-shadow: 0 4px 14px rgba(159, 18, 57, 0.30);
}
.btn-secondary {
  background: #1F1A1D; color: #F5F2F3; border: 1px solid #332B2F;
  padding: 9px 14px; border-radius: 10px; font-size: 12.5px; font-weight: 600;
  display: inline-flex; align-items: center; gap: 6px;
}

/* Tactile Elevated Cards (Not Flat!) */
.card {
  background: linear-gradient(180deg, #191518 0%, #151214 100%);
  border: 1px solid #2B2428;
  border-radius: 16px; padding: 19px 21px;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04), 0 8px 24px rgba(0, 0, 0, 0.28);
}
.card-wine {
  background: linear-gradient(155deg, #27131B 0%, #181215 100%);
  border: 1px solid #511E2F;
  border-radius: 16px; padding: 19px 21px;
  box-shadow: inset 0 1px 0 rgba(253, 164, 175, 0.08), 0 10px 26px rgba(0, 0, 0, 0.32);
}
.card-sub {
  background: #1E191C; border: 1px solid #2F272B;
  border-radius: 12px; padding: 12px 14px;
}
.card-head {
  display: flex; align-items: center; justify-content: space-between; margin-bottom: 13px;
}
.card-label {
  font-size: 13px; font-weight: 600; color: #A6989F;
  display: flex; align-items: center; gap: 7px;
}
.card-title { font-size: 15px; font-weight: 700; color: #FAF7F8; letter-spacing: -0.2px; }

/* Pills */
.pill {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 11.5px; font-weight: 600; padding: 4px 10px; border-radius: 999px;
}
.p-bordo { background: #2F131D; color: #FDA4AF; border: 1px solid #591D31; }
.p-gold { background: #292112; color: #FDE047; border: 1px solid #4F3E18; }
.p-green { background: #10261F; color: #34D399; border: 1px solid #1C4537; }
.p-blue { background: #10222E; color: #38BDF8; border: 1px solid #1B3E52; }
.p-muted { background: #211C1F; color: #B5A8AE; border: 1px solid #322A2E; }

.grid { display: grid; gap: 16px; }
.g-2 { grid-template-columns: 1fr 1fr; }
.g-3 { grid-template-columns: 1fr 1fr 1fr; }
.bar-track { height: 7px; border-radius: 999px; background: #2B2428; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; }

table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
th {
  text-align: left; color: #85777E; font-weight: 600; padding: 7px 9px;
  border-bottom: 1px solid #2A2326; font-size: 11px; text-transform: uppercase; letter-spacing: 0.5px;
}
td { padding: 9px 9px; border-bottom: 1px solid #221C1F; color: #EAE4E7; vertical-align: middle; }
tr:last-child td { border-bottom: none; }

.input-box {
  display: flex; align-items: center; gap: 10px;
  background: #1E191C; border: 1.5px solid #332A2F;
  border-radius: 12px; padding: 9px 12px 9px 14px;
}

/* Tactile Checkboxes */
.chk-on {
  width: 21px; height: 21px; border-radius: 6px;
  background: #BE123C; color: #FFF; border: 1px solid #F43F5E;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.chk-off {
  width: 21px; height: 21px; border-radius: 6px;
  background: #171315; border: 1.8px solid #4A3E44; flex-shrink: 0;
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
          <div style="font-size:11.5px; color:#8C7D84;">Kas Kazanımı • 59,5 kg</div>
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
        <img src="{asset('avatar_elif.png')}" style="width:58px; height:58px; border-radius:50%; object-fit:cover; border:2.5px solid #BE123C;"/>
        <div style="position:absolute; right:-2px; bottom:-2px; width:22px; height:22px; border-radius:50%; background:#9F1239; border:2px solid #0D0B0C; color:#FFF; display:flex; align-items:center; justify-content:center;">{ICONS['camera']}</div>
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
          <div style="font-size:11px; color:#8C7D84;">Boy</div>
          <div class="tnum" style="font-size:19px; font-weight:700; margin-top:3px;">168 <span style="font-size:12px; color:#8C7D84;">cm</span></div>
        </div>
        <div class="card-sub">
          <div style="font-size:11px; color:#8C7D84;">Güncel Kilo</div>
          <div class="tnum" style="font-size:19px; font-weight:700; margin-top:3px;">59,5 <span style="font-size:12px; color:#8C7D84;">kg</span></div>
        </div>
        <div class="card-sub">
          <div style="font-size:11px; color:#8C7D84;">BMR / TDEE</div>
          <div class="tnum" style="font-size:16px; font-weight:700; margin-top:5px;">1374 / 2130</div>
        </div>
        <div class="card-sub" style="border-color:#591D31; background:#241219;">
          <div style="font-size:11px; color:#FDA4AF;">Günlük Kota</div>
          <div class="tnum" style="font-size:19px; font-weight:800; color:#FFF; margin-top:3px;">2.380 <span style="font-size:11px; color:#FDA4AF;">kcal</span></div>
        </div>
      </div>

      <div>
        <div style="font-size:12.5px; font-weight:600; color:#A6989F; margin-bottom:9px;">Fizyolojik Hedef</div>
        <div class="grid g-3" style="gap:10px;">
          <div style="background:#2A131C; border:1.5px solid #E11D48; border-radius:12px; padding:12px;">
            <div style="font-size:13px; font-weight:700; color:#FFF;">Kas Kazanımı</div>
            <div style="font-size:11.5px; color:#FECDD3; margin-top:4px;">+250 kcal • 119 g Protein<br>4 Gün Üst/Alt Salon</div>
          </div>
          <div class="card-sub">
            <div style="font-size:13px; font-weight:600;">Yağ Yakımı</div>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:4px;">-400 kcal • 130 g Protein<br>Definasyon temposu</div>
          </div>
          <div class="card-sub">
            <div style="font-size:13px; font-weight:600;">Form Koruma</div>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:4px;">TDEE dengesi<br>Sürdürülebilir rutin</div>
          </div>
        </div>
      </div>

      <div>
        <div style="font-size:12.5px; font-weight:600; color:#A6989F; margin-bottom:9px;">Alerjen Kalkanı (Sıfır İhlal Ön Filtresi)</div>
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
          <div><div style="font-size:11px; color:#8C7D84;">Haftalık Mutfak Bütçesi</div><div class="tnum" style="font-size:20px; font-weight:800;">550 ₺</div></div>
          <span class="pill p-muted">Düzenle</span>
        </div>
      </div>
    </div>

    <!-- Right: BEFORE / AFTER PROGRESS PHOTOS GALLERY -->
    <div class="card-wine" style="display:flex; flex-direction:column; gap:14px;">
      <div class="card-head" style="margin-bottom:0;">
        <div>
          <div class="card-title">Fiziksel Gelişim (Önce / Sonra)</div>
          <div style="font-size:12px; color:#A6989F; margin-top:2px;">10 haftalık kas kazanımı dönüşüm takibi</div>
        </div>
        <div class="btn-primary" style="padding:7px 12px; font-size:12px;">{ICONS['camera']} Fotoğraf Ekle</div>
      </div>

      <div class="grid g-2" style="gap:12px; flex:1;">
        <!-- BEFORE -->
        <div style="position:relative; border-radius:14px; overflow:hidden; border:1px solid #3A2A31; background:#0F0C0E;">
          <img src="{asset('progress_before.png')}" style="width:100%; height:100%; object-fit:cover; object-position:top center;"/>
          <div style="position:absolute; top:10px; left:10px; background:rgba(13,11,12,0.82); border:1px solid rgba(255,255,255,0.14); padding:4px 10px; border-radius:999px; font-size:11px; font-weight:700; color:#E4E4E7;">ÖNCE • Başlangıç</div>
          <div style="position:absolute; inset:auto 0 0 0; background:linear-gradient(0deg, rgba(13,11,12,0.92) 0%, transparent 100%); padding:28px 14px 12px;">
            <div class="tnum" style="font-size:15px; font-weight:800;">56,8 kg</div>
            <div style="font-size:11.5px; color:#C4B5BC;">12 Ekim 2026 • 1. Hafta</div>
          </div>
        </div>
        <!-- AFTER -->
        <div style="position:relative; border-radius:14px; overflow:hidden; border:1.5px solid #BE123C; background:#0F0C0E;">
          <img src="{asset('progress_after.png')}" style="width:100%; height:100%; object-fit:cover; object-position:top center;"/>
          <div style="position:absolute; top:10px; left:10px; background:#9F1239; padding:4px 10px; border-radius:999px; font-size:11px; font-weight:700; color:#FFF;">SONRA • Güncel</div>
          <div style="position:absolute; inset:auto 0 0 0; background:linear-gradient(0deg, rgba(13,11,12,0.94) 0%, transparent 100%); padding:28px 14px 12px;">
            <div class="tnum" style="font-size:15px; font-weight:800; color:#FFF;">59,5 kg <span style="font-size:12px; color:#34D399;">(+2,7 kg)</span></div>
            <div style="font-size:11.5px; color:#FECDD3;">17 Aralık 2026 • 10. Hafta</div>
          </div>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:8px;" class="tnum">
        <div class="card-sub" style="padding:9px 11px; text-align:center;">
          <div style="font-size:10.5px; color:#8C7D84;">Kilo Değişimi</div>
          <div style="font-size:14px; font-weight:800; color:#34D399; margin-top:2px;">+2,7 kg</div>
        </div>
        <div class="card-sub" style="padding:9px 11px; text-align:center;">
          <div style="font-size:10.5px; color:#8C7D84;">Bench 1RM Artışı</div>
          <div style="font-size:14px; font-weight:800; color:#FDE047; margin-top:2px;">+9,8 kg</div>
        </div>
        <div class="card-sub" style="padding:9px 11px; text-align:center;">
          <div style="font-size:10.5px; color:#8C7D84;">Tamamlanan</div>
          <div style="font-size:14px; font-weight:800; color:#FDA4AF; margin-top:2px;">38 Antrenman</div>
        </div>
      </div>

      <div style="display:flex; align-items:center; justify-content:space-between; font-size:11.5px; color:#A6989F; background:rgba(13,11,12,0.55); border:1px solid #32242A; border-radius:10px; padding:8px 12px;">
        <span style="display:inline-flex; align-items:center; gap:6px; color:#D4C5CC;">{ICONS['lock']} Gelişim fotoğrafların yalnızca kendi cihazında şifreli tutulur.</span>
        <span style="color:#FDA4AF; font-weight:600;">Tüm Tarihler (6)</span>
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
        <circle cx="75" cy="75" r="60" stroke="#2D1D23" stroke-width="11" fill="none"/>
        <circle cx="75" cy="75" r="60" stroke="#E11D48" stroke-width="11" fill="none"
                stroke-dasharray="377" stroke-dashoffset="118" stroke-linecap="round" transform="rotate(-90 75 75)"/>
        <text x="75" y="72" text-anchor="middle" fill="#FAF7F8" font-size="25" font-weight="800" font-family="Inter">905</text>
        <text x="75" y="91" text-anchor="middle" fill="#C4B5BC" font-size="11" font-weight="600" font-family="Inter">kcal kaldı</text>
      </svg>
      <div style="flex:1; display:flex; flex-direction:column; gap:7px;">
        <div style="font-size:11px; font-weight:700; color:#FDA4AF; text-transform:uppercase; letter-spacing:0.7px;">Günlük Kalori Dengesi</div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#B5A8AE;">Temel Hedef</span><b>2.380 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#FB7185;">Antrenman</span><b style="color:#FB7185;">+465 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px; border-top:1px solid #3D222C; padding-top:6px;"><span style="color:#B5A8AE;">Toplam Kota</span><b>2.845 kcal</b></div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:#B5A8AE;">Alınan</span><b>1.940 kcal</b></div>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:4px;">
        <span class="card-label">{ICONS['flame']} Antrenman</span>
        <span class="pill p-bordo">Zorluk 8/10</span>
      </div>
      <div>
        <div class="tnum" style="font-size:30px; font-weight:800; letter-spacing:-0.8px;">+465 <span style="font-size:14px; font-weight:600; color:#8C7D84;">kcal</span></div>
        <div style="font-size:12.5px; color:#A6989F; margin-top:4px;">Üst Vücut A • 55 dakika</div>
      </div>
      <div style="background:#2A131B; color:#FECDD3; border:1px solid #4A1C2B; border-radius:10px; padding:8px 11px; font-size:11.5px; font-weight:600;">
        Toparlanma için protein hedefin +16 g artırıldı.
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-head" style="margin-bottom:4px;">
        <span class="card-label">{ICONS['droplet']} Su Takibi</span>
        <span class="pill p-blue">%79</span>
      </div>
      <div>
        <div class="tnum" style="font-size:28px; font-weight:800; letter-spacing:-0.8px;">2,75 <span style="font-size:14px; font-weight:600; color:#8C7D84;">/ 3,50 L</span></div>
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
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#A6989F;">Protein</span><b>114 / 135 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:84%; background:#E11D48;"></div></div>
        </div>
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#A6989F;">Karbonhidrat</span><b>228 / 345 g</b></div>
          <div class="bar-track"><div class="bar-fill" style="width:66%; background:#EAB308;"></div></div>
        </div>
        <div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:#A6989F;">Yağ</span><b>58 / 76 g</b></div>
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
          <span style="font-size:12px; color:#8C7D84;">Ne yediğini günlük dilde yaz, makroların anında işlensin</span>
        </div>
        <div class="input-box">
          <span style="color:#8C7D84; display:flex;">{ICONS['mic']}</span>
          <div style="flex:1; font-size:13.5px; font-weight:500;">180g ızgara tavuk göğsü, 1 tabak bulgur pilavı ve 1 ölçek whey</div>
          <div class="btn-primary" style="padding:8px 14px; font-size:12.5px;">Kaydet</div>
        </div>
        <div class="grid g-3" style="gap:10px; margin-top:12px;">
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Izgara Tavuk Göğsü</div>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">180 g • 297 kcal</div>
            <div style="font-size:11.5px; color:#FDA4AF; font-weight:700; margin-top:5px;">55,8 g protein</div>
          </div>
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Bulgur Pilavı</div>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">1 tabak • 240 kcal</div>
            <div style="font-size:11.5px; color:#FDE047; font-weight:600; margin-top:5px;">7,2 g protein</div>
          </div>
          <div class="card-sub">
            <div style="font-size:12.5px; font-weight:700;">Whey İzole</div>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">1 ölçek • 118 kcal</div>
            <div style="font-size:11.5px; color:#34D399; font-weight:700; margin-top:5px;">25,0 g protein</div>
          </div>
        </div>
      </div>

      <!-- Tonight's Pantry Recipe Suggestion WITH REAL FOOD PHOTO -->
      <div class="card" style="flex:1; display:flex; align-items:center; gap:18px; padding:16px 20px;">
        <img src="{asset('food_tavuk_sote.png')}" style="width:128px; height:106px; border-radius:12px; object-fit:cover; border:1px solid #352A2F; flex-shrink:0;"/>
        <div style="flex:1; display:flex; flex-direction:column; gap:6px;">
          <div style="display:flex; align-items:center; gap:8px;">
            <span class="pill p-green">{ICONS['shield']} Laktozsuz &amp; Fıstıksız</span>
            <span class="pill p-bordo">Dolabındakilerle %94 uyumlu</span>
          </div>
          <div style="font-size:16px; font-weight:700;">Akşam Önerisi: Tavuklu Sebzeli Sote &amp; Pilav</div>
          <div style="font-size:12px; color:#A6989F;">25 dk • 540 kcal • 44 g protein • Kalan makrona tam uyuyor, sadece 1 eksik.</div>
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
        <span style="font-size:12px; font-weight:600; color:#FDA4AF;">Tümünü Gör</span>
      </div>
      <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #262023;">
          <div><div style="font-size:13.5px; font-weight:600;">Yulaf, 3 Yumurta ve Muz</div><div style="font-size:12px; color:#8C7D84;">Kahvaltı • 08:30</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">540 kcal</div><div style="font-size:11.5px; color:#A6989F;">32 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #262023;">
          <div><div style="font-size:13.5px; font-weight:600;">Mercimek Çorbası &amp; Pirinç Pilavı</div><div style="font-size:12px; color:#8C7D84;">Öğle Yemeği • 13:15 • Ev tarifi</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">620 kcal</div><div style="font-size:11.5px; color:#A6989F;">24 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #262023;">
          <div><div style="font-size:13.5px; font-weight:600; color:#FDA4AF;">Üst Vücut A Antrenmanı</div><div style="font-size:12px; color:#8C7D84;">17:45 • Yeni Bench 1RM: 68,3 kg</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700; color:#FB7185;">+465 kcal</div><div style="font-size:11.5px; color:#A6989F;">14.820 kg hacim</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0; border-bottom:1px solid #262023;">
          <div><div style="font-size:13.5px; font-weight:600;">Kreatin (5 g) + Whey İzole</div><div style="font-size:12px; color:#8C7D84;">Takviye • 18:50 • Su hedefi +500 ml</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">118 kcal</div><div style="font-size:11.5px; color:#34D399;">+25 g protein</div></div>
        </div>
        <div style="display:flex; justify-content:space-between; padding:10px 0 0;">
          <div><div style="font-size:13.5px; font-weight:600;">Izgara Tavuk &amp; Bulgur Pilavı</div><div style="font-size:12px; color:#8C7D84;">Akşam • 20:10</div></div>
          <div class="tnum" style="text-align:right;"><div style="font-weight:700;">537 kcal</div><div style="font-size:11.5px; color:#A6989F;">63 g protein</div></div>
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
            <tr style="background:#26141B;">
              <td>
                <div style="display:flex; align-items:center; gap:10px;">
                  <img src="{asset('ex_bench_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1.5px solid #BE123C;"/>
                  <div><b>Barbell Bench Press</b><br><span style="font-size:11px; color:#FDA4AF;">Göğüs • Barbell • Seçili</span></div>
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
                  <img src="{asset('ex_incline_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1px solid #352A2F;"/>
                  <div><b>Incline Dumbbell Press</b><br><span style="font-size:11px; color:#8C7D84;">Üst Göğüs • Dambıl</span></div>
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
                  <img src="{asset('ex_lat_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1px solid #352A2F;"/>
                  <div><b>Wide-Grip Lat Pulldown</b><br><span style="font-size:11px; color:#8C7D84;">Sırt • Kablo</span></div>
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
                  <img src="{asset('ex_ohp_0.jpg')}" style="width:48px; height:36px; border-radius:7px; object-fit:cover; border:1px solid #352A2F;"/>
                  <div><b>Dumbbell Shoulder Press</b><br><span style="font-size:11px; color:#8C7D84;">Omuz • Dambıl</span></div>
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
                <stop offset="0%" stop-color="#E11D48" stop-opacity="0.32"/>
                <stop offset="100%" stop-color="#E11D48" stop-opacity="0.0"/>
              </linearGradient>
            </defs>
            <g stroke="#292226" stroke-width="1">
              <line x1="36" y1="18" x2="442" y2="18"/><line x1="36" y1="50" x2="442" y2="50"/>
              <line x1="36" y1="82" x2="442" y2="82"/><line x1="36" y1="112" x2="442" y2="112"/>
            </g>
            <g fill="#85777E" font-size="10" font-family="Inter">
              <text x="2" y="22">70kg</text><text x="2" y="54">65kg</text><text x="2" y="86">60kg</text><text x="2" y="115">55kg</text>
              <text x="52" y="128">Hft 1</text><text x="128" y="128">Hft 2</text><text x="204" y="128">Hft 3</text>
              <text x="280" y="128">Hft 4</text><text x="356" y="128">Hft 5</text><text x="418" y="128" fill="#FAF7F8" font-weight="700">Bugün</text>
            </g>
            <path d="M 60,104 L 136,92 L 212,80 L 288,62 L 364,48 L 430,26 L 430,112 L 60,112 Z" fill="url(#bordoFade)"/>
            <polyline fill="none" stroke="#F43F5E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"
                      points="60,104 136,92 212,80 288,62 364,48 430,26"/>
            <g fill="#0D0B0C" stroke="#F43F5E" stroke-width="2.4">
              <circle cx="60" cy="104" r="4"/><circle cx="136" cy="92" r="4"/><circle cx="212" cy="80" r="4"/>
              <circle cx="288" cy="62" r="4"/><circle cx="364" cy="48" r="4"/><circle cx="430" cy="26" r="5" fill="#FDE047" stroke="#BE123C"/>
            </g>
          </svg>
          <div class="card-sub" style="width:162px; padding:10px 12px;">
            <div style="font-size:10.5px; color:#8C7D84; font-weight:600; text-transform:uppercase;">6 Haftalık Artış</div>
            <div class="tnum" style="font-size:21px; font-weight:800; color:#FDE047; margin:3px 0;">+9,8 kg</div>
            <div style="font-size:11px; color:#B5A8AE; line-height:1.45;">Son 2 haftada RPE ≤ 8 ile tamamlandı → <b>57,5 kg</b> hazır.</div>
          </div>
        </div>
      </div>

      <!-- NEW: PROGRAM DURATION & PROGRESS BAR -->
      <div class="card-wine" style="padding:13px 18px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
          <div style="display:flex; align-items:center; gap:8px;">
            <span style="color:#FDA4AF; display:flex;">{ICONS['calendar']}</span>
            <b style="font-size:13.5px;">Program Süreci: 4 Günlük Üst/Alt Hipertrofi</b>
            <span class="pill p-bordo">6. Hafta / 12 Hafta</span>
          </div>
          <span class="tnum" style="font-size:12.5px; font-weight:700; color:#FDE047;">%50 Tamamlandı • Bitişe 38 Gün</span>
        </div>
        <div class="bar-track" style="height:9px; background:#2D1A21;">
          <div class="bar-fill" style="width:50%; background:linear-gradient(90deg, #9F1239 0%, #E11D48 70%, #FDE047 100%);"></div>
        </div>
        <div class="tnum" style="display:flex; justify-content:space-between; font-size:11.5px; color:#B5A8AE; margin-top:7px;">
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
            <div style="font-size:11.5px; color:#A6989F;">Ana Kas: Göğüs • Yardımcı: Ön Omuz, Arka Kol</div>
          </div>
          <span class="pill p-muted">Orta Seviye</span>
        </div>
        <!-- 2-frame real form photos -->
        <div class="grid g-2" style="gap:10px; margin-bottom:11px;">
          <div style="position:relative; border-radius:10px; overflow:hidden; border:1px solid #352A2F;">
            <img src="{asset('ex_bench_0.jpg')}" style="width:100%; height:132px; object-fit:cover;"/>
            <div style="position:absolute; bottom:6px; left:6px; background:rgba(13,11,12,0.86); padding:3px 8px; border-radius:6px; font-size:10.5px; font-weight:700; color:#FAF7F8;">1. Başlangıç Formu</div>
          </div>
          <div style="position:relative; border-radius:10px; overflow:hidden; border:1.5px solid #BE123C;">
            <img src="{asset('ex_bench_1.jpg')}" style="width:100%; height:132px; object-fit:cover;"/>
            <div style="position:absolute; bottom:6px; left:6px; background:#9F1239; padding:3px 8px; border-radius:6px; font-size:10.5px; font-weight:700; color:#FFF;">2. İniş / Kasılma</div>
          </div>
        </div>
        <div style="font-size:12px; color:#D4C5CC; line-height:1.55; display:flex; flex-direction:column; gap:4px;">
          <div><b style="color:#FDA4AF;">1.</b> Sehpaya sırt üstü uzan, kürek kemiklerini hafifçe geri sık ve barı omuz genişliğinin biraz dışında kavra.</div>
          <div><b style="color:#FDA4AF;">2.</b> Nefes alarak barı 2 saniyede kontrollü biçimde göğüs ortasına indir; dirsekleri ~45° açıda tut.</div>
          <div><b style="color:#FDA4AF;">3.</b> Nefes vererek barı güçlü ama kontrollü biçimde başlangıç noktasına it.</div>
        </div>
      </div>

      <!-- Smart Substitution -->
      <div class="card" style="padding:15px 18px; flex:1; display:flex; flex-direction:column; gap:10px;">
        <div class="card-head" style="margin-bottom:2px;">
          <span class="card-title">Alet Dolu mu? Hemen Değiştir</span>
          <span class="pill p-bordo">Aynı Kas Grubu</span>
        </div>
        <div style="background:#26131A; border:1.5px solid #BE123C; border-radius:12px; padding:11px 13px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <b style="font-size:13.5px;">Flat Dumbbell Bench Press</b>
            <div style="font-size:11.5px; color:#FECDD3; margin-top:2px;">Dambıl • Önerilen: 22,5 kg × 2 • <b>%96 Uyum</b></div>
          </div>
          <div class="btn-primary" style="padding:6px 11px; font-size:11.5px;">{ICONS['swap']} Değiştir</div>
        </div>
        <div class="card-sub" style="padding:10px 13px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <b style="font-size:13px;">Machine Chest Press</b>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">Makine • Kontrollü eklem yükü • %92 Uyum</div>
          </div>
          <div class="btn-secondary" style="padding:5px 11px; font-size:11.5px;">Seç</div>
        </div>
        <div class="card-sub" style="padding:10px 13px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <b style="font-size:13px;">Ağırlıklı Şınav (Ev / Ekipmansız)</b>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">Vücut Ağırlığı • %87 Uyum</div>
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
        <span style="color:#8C7D84; display:flex;">{ICONS['search']}</span>
        <span style="font-size:12.5px; color:#8C7D84;">Malzeme ara veya ekle...</span>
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

      <div style="border-top:1px solid #262023; padding-top:14px; display:flex; flex-direction:column; gap:9px;">
        <div style="font-size:12px; font-weight:600; color:#A6989F;">Tercihler</div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#A6989F;">Öğün Türü</span><b>Ana Yemek</b>
        </div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#A6989F;">Kalan Kalorine Uygun</span><b style="color:#FDA4AF;">En fazla 905 kcal</b>
        </div>
        <div class="card-sub" style="padding:10px 12px; display:flex; justify-content:space-between; font-size:12.5px;">
          <span style="color:#A6989F;">Hazırlama Süresi</span><b>En fazla 35 dk</b>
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
        <img src="{asset('food_tavuk_sote.png')}" style="width:176px; height:158px; border-radius:12px; object-fit:cover; border:1px solid #511E2F; flex-shrink:0;"/>
        <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
              <div style="display:flex; align-items:center; gap:8px;">
                <b style="font-size:17px;">Tavuklu Sebzeli Sote &amp; Pirinç Pilavı</b>
                <span class="pill p-green">{ICONS['shield']} Güvenli</span>
              </div>
              <span class="pill p-bordo">%94 Uyumlu</span>
            </div>
            <div class="tnum" style="font-size:12.5px; color:#B5A8AE; display:flex; gap:14px; align-items:center;">
              <span style="display:inline-flex; align-items:center; gap:4px;">{ICONS['clock']} 25 dk</span>
              <span>540 kcal</span><b style="color:#FFF;">44 g protein</b><span>Kolay</span>
            </div>
          </div>
          <div style="display:flex; gap:10px; font-size:12px;">
            <div style="flex:1; background:#10261F; border:1px solid #1C4537; border-radius:9px; padding:7px 10px; color:#D1FAE5;">
              <b style="color:#34D399;">Evde Var (7/8):</b> tavuk göğsü, soğan, yeşil biber, domates, sarımsak, zeytinyağı, salça
            </div>
            <div style="width:155px; background:#2A131A; border:1px solid #511E2F; border-radius:9px; padding:7px 10px; color:#FECDD3;">
              <b style="color:#FB7185;">Eksik (1):</b> kekik
            </div>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-size:12px; color:#C4B5BC;">Kalan protein hedefinin tamamını karşılar.</span>
            <div style="display:flex; gap:8px;">
              <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Yapılışı Gör</div>
              <div class="btn-primary" style="padding:7px 13px; font-size:12px;">{ICONS['bag']} Eksiği Sepete Ekle</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Recipe 2 -->
      <div class="card" style="padding:16px 18px; display:flex; gap:18px; align-items:stretch;">
        <img src="{asset('food_tavuk_guvec.png')}" style="width:176px; height:146px; border-radius:12px; object-fit:cover; border:1px solid #322A2E; flex-shrink:0;"/>
        <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
              <div style="display:flex; align-items:center; gap:8px;">
                <b style="font-size:16px;">Fırında Sebzeli Tavuk Güveç</b>
                <span class="pill p-green">{ICONS['shield']} Güvenli</span>
              </div>
              <span class="pill p-muted">%89 Uyumlu</span>
            </div>
            <div class="tnum" style="font-size:12.5px; color:#A6989F; display:flex; gap:14px;">
              <span>30 dk pişirme</span><span>485 kcal</span><b style="color:#FAF7F8;">41 g protein</b>
            </div>
          </div>
          <div style="display:flex; gap:10px; font-size:12px;">
            <div style="flex:1; background:#1E191C; border-radius:9px; padding:7px 10px; color:#D4C5CC;">
              <b style="color:#34D399;">Evde Var (6/8):</b> tavuk, soğan, domates, biber, sarımsak, zeytinyağı
            </div>
            <div style="width:155px; background:#1E191C; border-radius:9px; padding:7px 10px; color:#FDA4AF;">
              <b>Eksik (2):</b> patates, mantar
            </div>
          </div>
          <div style="display:flex; justify-content:flex-end; gap:8px;">
            <div class="btn-secondary" style="padding:7px 13px; font-size:12px;">Yapılışı Gör</div>
            <div class="btn-secondary" style="padding:7px 13px; font-size:12px; border-color:#BE123C; color:#FDA4AF;">Eksikleri Sepete Ekle</div>
          </div>
        </div>
      </div>

      <!-- Recipe 3 -->
      <div class="card" style="padding:14px 18px; display:flex; gap:18px; align-items:center;">
        <img src="{asset('food_menemen.png')}" style="width:176px; height:102px; border-radius:12px; object-fit:cover; border:1px solid #322A2E; flex-shrink:0;"/>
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
            <td><b>Kırmızı Mercimek (1 kg)</b><br><span style="font-size:11.5px; color:#8C7D84;">Bitkisel protein &amp; lif</span></td>
            <td><span class="pill p-muted">Bakliyat</span></td>
            <td><b>240 g</b></td>
            <td style="text-align:right;"><b>58 ₺</b></td>
          </tr>
          <tr>
            <td><div class="chk-off"></div></td>
            <td><b>Yulaf Ezmesi (1 kg)</b><br><span style="font-size:11.5px; color:#8C7D84;">Haftalık kahvaltı için</span></td>
            <td><span class="pill p-muted">Kuru Gıda</span></td>
            <td><b>130 g</b></td>
            <td style="text-align:right;"><b>64 ₺</b></td>
          </tr>
          <tr>
            <td><div class="chk-off"></div></td>
            <td><b>Köy Yumurtası (15'li)</b><br><span style="font-size:11.5px; color:#8C7D84;">Evdeki 6 adet düşüldü</span></td>
            <td><span class="pill p-blue">Kahvaltılık</span></td>
            <td><b>95 g</b></td>
            <td style="text-align:right;"><b>75 ₺</b></td>
          </tr>
          <tr>
            <td><div class="chk-on">{ICONS['check']}</div></td>
            <td><span style="text-decoration:line-through; color:#7C6E75;">Ispanak &amp; Mantar (750 g)</span></td>
            <td><span class="pill p-green">Manav</span></td>
            <td style="color:#7C6E75;">22 g</td>
            <td style="text-align:right; color:#7C6E75;">68 ₺</td>
          </tr>
          <tr>
            <td><div class="chk-on">{ICONS['check']}</div></td>
            <td><span style="text-decoration:line-through; color:#7C6E75;">Patates &amp; Mevsim Yeşilliği</span></td>
            <td><span class="pill p-green">Manav</span></td>
            <td style="color:#7C6E75;">14 g</td>
            <td style="text-align:right; color:#7C6E75;">42 ₺</td>
          </tr>
        </tbody>
      </table>

      <div style="margin-top:auto; background:#1E191C; border:1px solid #30282C; border-radius:12px; padding:12px 15px; display:flex; justify-content:space-between; align-items:center;">
        <span style="font-size:12.5px; color:#D4C5CC;">Zeytinyağı, pirinç, salça ve soğan dolabında olduğu için listeden çıkarıldı.</span>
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
            <span style="color:#C4B5BC;">Haftalık Bütçe Sınırın</span>
            <b style="color:#FAF7F8; font-size:15px;">550 ₺</b>
          </div>
          <div class="bar-track" style="height:9px; background:#2E1A22;"><div class="bar-fill" style="width:89%; background:linear-gradient(90deg, #9F1239, #E11D48);"></div></div>
          <div class="tnum" style="display:flex; justify-content:space-between; font-size:11.5px; color:#A6989F; margin-top:5px;">
            <span>Sepet Tutarı: 492 ₺</span><span>Kalan Bütçe: 58 ₺</span>
          </div>
        </div>

        <div class="grid g-2" style="gap:10px; margin-bottom:14px;">
          <div class="card-sub">
            <div style="font-size:11.5px; color:#8C7D84;">Standart Alışveriş</div>
            <div class="tnum" style="font-size:22px; font-weight:700; color:#8C7D84; text-decoration:line-through; margin-top:3px;">640 ₺</div>
          </div>
          <div style="background:#10261F; border:1px solid #1C4537; border-radius:12px; padding:12px 14px;">
            <div style="font-size:11.5px; color:#6EE7B7;">Akıllı Sepetin</div>
            <div class="tnum" style="font-size:24px; font-weight:800; color:#34D399; margin-top:3px;">492 ₺</div>
          </div>
        </div>

        <div class="card-sub tnum" style="display:flex; flex-direction:column; gap:7px; font-size:12.5px;">
          <div style="display:flex; justify-content:space-between;"><span style="color:#A6989F;">Toplam Haftalık Protein</span><b style="color:#FAF7F8;">731 g (%100 Hedef)</b></div>
          <div style="display:flex; justify-content:space-between;"><span style="color:#A6989F;">Gram Protein Maliyeti</span><b style="color:#34D399;">0,67 ₺ / g</b></div>
          <div style="display:flex; justify-content:space-between;"><span style="color:#A6989F;">Alerjen Kontrolü</span><b style="color:#34D399;">Laktoz &amp; Fıstık Yok</b></div>
        </div>
      </div>

      <div class="card" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <div class="card-title" style="margin-bottom:8px;">Esnek Bütçe Güvencesi</div>
          <div style="font-size:12.5px; color:#A6989F; line-height:1.6;">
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
        <div style="display:flex; align-items:center; justify-content:space-between; background:#23131A; border:1px solid #4C1C2D; border-radius:11px; padding:10px 13px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="chk-on">{ICONS['check']}</div>
            <div>
              <div style="font-size:13.5px; font-weight:700;">Whey Protein İzole <span style="font-weight:500; color:#C4B5BC;">• 1 Ölçek (30 g)</span></div>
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
        <div style="display:flex; align-items:center; justify-content:space-between; background:#1C171A; border:1px solid #2D2529; border-radius:11px; padding:10px 13px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="chk-off"></div>
            <div>
              <div style="font-size:13.5px; font-weight:600;">Vitamin D3 + K2 <span style="font-weight:500; color:#8C7D84;">• 2000 IU</span></div>
              <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">Planlanan: Akşam yemeğiyle birlikte</div>
            </div>
          </div>
          <span class="pill p-gold">Bekliyor</span>
        </div>

        <!-- Unchecked 4 -->
        <div style="display:flex; align-items:center; justify-content:space-between; background:#1C171A; border:1px solid #2D2529; border-radius:11px; padding:10px 13px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div class="chk-off"></div>
            <div>
              <div style="font-size:13.5px; font-weight:600;">Magnezyum Glisinat <span style="font-weight:500; color:#8C7D84;">• 400 mg</span></div>
              <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">Planlanan: Uyku öncesi toparlanma (23:00)</div>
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
            <div style="font-size:13px; font-weight:600; color:#D4C5CC;">Pre-Workout (Kafein + Sitrülin)</div>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">Yalnızca ağır bacak günleri • Bugün alınmadı</div>
          </div>
          <div class="btn-secondary" style="padding:5px 10px; font-size:11px;">+ Ekle</div>
        </div>
        <div class="card-sub" style="display:flex; justify-content:space-between; align-items:center;">
          <div>
            <div style="font-size:13px; font-weight:600; color:#D4C5CC;">Elektrolit &amp; BCAA Karışımı</div>
            <div style="font-size:11.5px; color:#8C7D84; margin-top:2px;">Uzun kardiyo günleri • Bugün kullanılmadı</div>
          </div>
          <div class="btn-secondary" style="padding:5px 10px; font-size:11px;">+ Ekle</div>
        </div>
        <div class="card-sub" style="display:flex; justify-content:space-between; align-items:center; border-color:#4A202C;">
          <div>
            <div style="font-size:13px; font-weight:600; color:#FDA4AF;">Omega-3 Balık Yağı (1000 mg)</div>
            <div style="font-size:11.5px; color:#A6989F; margin-top:2px;">Evde stok tükendi • Bugün kullanılmadı</div>
          </div>
          <span class="pill p-bordo">Sepete Ekle</span>
        </div>
        <div style="margin-top:auto; font-size:11.5px; color:#8C7D84; padding-top:6px; border-top:1px solid #262023;">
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
        <g stroke="#292226" stroke-width="1">
          <line x1="42" y1="18" x2="520" y2="18"/><line x1="42" y1="60" x2="520" y2="60"/>
          <line x1="42" y1="102" x2="520" y2="102"/><line x1="42" y1="144" x2="520" y2="144"/>
        </g>
        <g fill="#85777E" font-size="10" font-family="Inter">
          <text x="2" y="22">3000</text><text x="2" y="64">2500</text><text x="2" y="106">2000</text><text x="2" y="148">1500</text>
        </g>
        <g font-family="Inter" font-size="11">
          <rect x="62" y="34" width="20" height="122" rx="5" fill="#2E252A"/><rect x="85" y="39" width="20" height="117" rx="5" fill="#BE123C"/>
          <text x="83" y="174" text-anchor="middle" fill="#A6989F">Pzt</text>
          <rect x="128" y="66" width="20" height="90" rx="5" fill="#2E252A"/><rect x="151" y="70" width="20" height="86" rx="5" fill="#BE123C"/>
          <text x="149" y="174" text-anchor="middle" fill="#A6989F">Sal</text>
          <rect x="194" y="28" width="20" height="128" rx="5" fill="#2E252A"/><rect x="217" y="33" width="20" height="123" rx="5" fill="#E11D48"/>
          <text x="215" y="174" text-anchor="middle" fill="#A6989F">Çar</text>
          <rect x="260" y="66" width="20" height="90" rx="5" fill="#2E252A"/><rect x="283" y="62" width="20" height="94" rx="5" fill="#BE123C"/>
          <text x="281" y="174" text-anchor="middle" fill="#A6989F">Per</text>
          <rect x="326" y="32" width="20" height="124" rx="5" fill="#2E252A"/><rect x="349" y="36" width="20" height="120" rx="5" fill="#E11D48"/>
          <text x="347" y="174" text-anchor="middle" fill="#A6989F">Cum</text>
          <rect x="392" y="42" width="20" height="114" rx="5" fill="#2E252A"/><rect x="415" y="46" width="20" height="110" rx="5" fill="#BE123C"/>
          <text x="413" y="174" text-anchor="middle" fill="#A6989F">Cmt</text>
          <rect x="458" y="30" width="20" height="126" rx="5" fill="#2E252A"/><rect x="481" y="60" width="20" height="96" rx="5" fill="#10B981"/>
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
          <div style="font-size:11.5px; color:#A6989F;">Antrenman Hacmi</div>
          <div style="font-size:23px; font-weight:800;">14.820 <span style="font-size:12px; color:#8C7D84;">kg</span></div>
          <div style="font-size:11px; color:#FDA4AF; font-weight:600;">Geçen haftaya göre +%6,4</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:11.5px; color:#A6989F;">Mutfak Tasarrufu</div>
          <div style="font-size:23px; font-weight:800; color:#34D399;">148 <span style="font-size:12px;">₺</span></div>
          <div style="font-size:11px; color:#A6989F;">Akıllı sepet &amp; kiler planı</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:11.5px; color:#A6989F;">Ortalama Protein</div>
          <div style="font-size:23px; font-weight:800;">126 <span style="font-size:12px; color:#8C7D84;">g / gün</span></div>
          <div style="font-size:11px; color:#34D399; font-weight:600;">Hedefin %98'i karşılandı</div>
        </div>
        <div class="card-sub" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div style="font-size:11.5px; color:#A6989F;">Hidrasyon Ortalaması</div>
          <div style="font-size:23px; font-weight:800; color:#38BDF8;">3,42 <span style="font-size:12px;">L / gün</span></div>
          <div style="font-size:11px; color:#A6989F;">18 günlük kreatin serisi</div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# LIGHT MODE VARIANT (WARM ALABASTER + LUXURY BURGUNDY)
# ==============================================================================
LIGHT_CSS = """
body { background: #F7F5F4; color: #161315; }
.sidebar { background: #FFFFFF; border-right-color: #E7E1E3; }
.brand-txt, .title, .card-title { color: #161315; }
.brand-sub, .nav-sec { color: #7C6E75; }
.nav-item { color: #574D52; }
.nav-item.active { background: #FFF1F2; color: #9F1239; border-color: #FECDD3; }
.nav-item.active svg { stroke: #BE123C; }
.theme-toggle { background: #F3EFF0; border-color: #E5DEE0; }
.theme-opt { color: #7C6E75; }
.theme-opt.on { background: #FFFFFF; color: #161315; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
.sidebar-footer { border-top-color: #E7E1E3; }
.subtitle, .card-label { color: #574D52; }
.card { background: #FFFFFF; border-color: #E7E1E3; box-shadow: 0 2px 10px rgba(22, 19, 21, 0.04); }
.card-wine { background: linear-gradient(155deg, #FFF5F6 0%, #FFFFFF 100%); border-color: #FECDD3; box-shadow: 0 2px 12px rgba(159, 18, 57, 0.06); }
.card-sub { background: #F9F7F7; border-color: #E9E2E4; }
.seg-control { background: #FFFFFF; border-color: #E5DEE0; }
.seg { color: #574D52; }
.seg.on { background: #161315; color: #FFFFFF; }
.icon-btn { background: #FFFFFF; border-color: #E5DEE0; color: #574D52; }
.input-box { background: #F9F7F7; border-color: #DDD4D7; }
.bar-track { background: #ECE6E8; }
.p-bordo { background: #FFE4E6; color: #9F1239; border-color: #FECDD3; }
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
    .replace('stroke="#2D1D23"', 'stroke="#F1E4E7"')
    .replace('stroke="#E11D48"', 'stroke="#9F1239"')
    .replace('fill="#FAF7F8"', 'fill="#161315"')
    .replace('fill="#C4B5BC"', 'fill="#7C6E75"')
    .replace('color:#FDA4AF;', 'color:#9F1239;')
    .replace('color:#FB7185;', 'color:#BE123C;')
    .replace('color:#FAF7F8;', 'color:#161315;')
    .replace('color:#B5A8AE;', 'color:#574D52;')
    .replace('color:#A6989F;', 'color:#574D52;')
    .replace('color:#FDE047;', 'color:#B45309;')
    .replace('background:#2A131B; color:#FECDD3; border:1px solid #4A1C2B;', 'background:#FFF1F2; color:#9F1239; border:1px solid #FECDD3;')
    .replace('background:#10222E; color:#38BDF8; border:1px solid #1B3E52;', 'background:#F0F9FF; color:#0369A1; border:1px solid #BAE6FD;')
    .replace('border-top:1px solid #3D222C;', 'border-top:1px solid #F1E4E7;')
    .replace('border-bottom:1px solid #262023;', 'border-bottom:1px solid #ECE6E8;')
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
