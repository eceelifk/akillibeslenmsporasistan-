"""
NEXUS FIT — 3 Gerçekçi Ticari Ürün Teması Örnek Tasarım Üreticisi
Sıfır emoji, sıfır neon parlama/gradyan, sıfır geliştirici jargonu.
Gerçek ince çizgili SVG ikonlar (Lucide tarzı), tabular-nums tipografi, satılabilir ürün dili.
"""

import os
import shutil
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DIR = os.path.abspath("design/theme_samples")
HTML_DIR = os.path.abspath("design/theme_samples_html")
ARTIFACT_DIR = r"C:\Users\elife\.gemini\antigravity\brain\76d2979f-aa8c-451e-bdf3-47af27cc9560"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)

# Clean 1.75px Lucide-style vector SVG icons (ZERO emojis!)
ICONS = {
    "home": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/></svg>',
    "dumbbell": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 6.5h11"/><path d="M6.5 17.5h11"/><path d="M3 10v4"/><path d="M21 10v4"/><path d="M6.5 6.5v11"/><path d="M17.5 6.5v11"/><path d="M3 12h3.5"/><path d="M17.5 12H21"/></svg>',
    "chef": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/></svg>',
    "bag": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>',
    "pill": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z"/><path d="m8.5 8.5 7 7"/></svg>',
    "user": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M20 21a8 8 0 1 0-16 0"/></svg>',
    "flame": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/></svg>',
    "droplet": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"/></svg>',
    "plus": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
    "mic": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/></svg>',
    "shield": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "arrow": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>',
    "check": '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>',
    "bell": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>',
}

THEMES = [
    {
        "file": "theme_1_equinox_plum",
        "label": "SEÇENEK 1 • EQUINOX EDITORIAL (AÇIK TAŞ GRİSİ + OLGUN MÜRDÜM MOR)",
        "bg": "#F5F4F0",
        "sidebar_bg": "#FFFFFF",
        "card_bg": "#FFFFFF",
        "subcard_bg": "#F9F8F5",
        "border": "#E6E4DD",
        "text": "#17171A",
        "text_sec": "#57534E",
        "text_muted": "#8C877E",
        "accent": "#5B21B6",          # Mature Deep Royal Plum (not neon!)
        "accent_soft": "#F3EFFC",
        "accent_text": "#FFFFFF",
        "accent_border": "#DDD6FE",
        "secondary": "#15803D",       # Calm botanical green
        "secondary_soft": "#ECFDF3",
        "warm": "#C2410C",            # Warm terracotta burn
        "warm_soft": "#FFF4ED",
        "water": "#0369A1",           # Clean slate blue
        "water_soft": "#F0F9FF",
        "track": "#ECEAE4",
        "shadow": "0 1px 2px rgba(20, 20, 22, 0.04)",
        "logo_bg": "#17171A",
        "logo_fg": "#FFFFFF",
    },
    {
        "file": "theme_2_whoop_matte",
        "label": "SEÇENEK 2 • WHOOP / HEVY PRO MATTE (SAF MAT KARBON + ATLETİK VOLT)",
        "bg": "#0B0B0D",
        "sidebar_bg": "#111114",
        "card_bg": "#151519",
        "subcard_bg": "#1C1C22",
        "border": "#26262E",
        "text": "#F4F4F5",
        "text_sec": "#A1A1AA",
        "text_muted": "#71717A",
        "accent": "#C6F135",          # Whoop / Nike Volt Lime (matte, crisp!)
        "accent_soft": "#1F2414",
        "accent_text": "#0B0B0D",
        "accent_border": "#36401B",
        "secondary": "#34D399",
        "secondary_soft": "#11241E",
        "warm": "#FB7185",
        "warm_soft": "#261519",
        "water": "#38BDF8",
        "water_soft": "#10212B",
        "track": "#27272F",
        "shadow": "none",
        "logo_bg": "#C6F135",
        "logo_fg": "#0B0B0D",
    },
    {
        "file": "theme_3_strava_coral",
        "label": "SEÇENEK 3 • STRAVA / MACROFACTOR CLEAN (SAF BEYAZ + GRAFİT + MERCAN)",
        "bg": "#F4F5F7",
        "sidebar_bg": "#FFFFFF",
        "card_bg": "#FFFFFF",
        "subcard_bg": "#F8F9FB",
        "border": "#E5E7EB",
        "text": "#111827",
        "text_sec": "#4B5563",
        "text_muted": "#9CA3AF",
        "accent": "#E84C22",          # Authentic Strava Athletic Coral-Orange
        "accent_soft": "#FEF2EE",
        "accent_text": "#FFFFFF",
        "accent_border": "#FCD5C9",
        "secondary": "#0F766E",       # Deep Teal
        "secondary_soft": "#F0FDFA",
        "warm": "#E84C22",
        "warm_soft": "#FEF2EE",
        "water": "#0284C7",
        "water_soft": "#F0F9FF",
        "track": "#E5E7EB",
        "shadow": "0 1px 3px rgba(17, 24, 39, 0.05)",
        "logo_bg": "#E84C22",
        "logo_fg": "#FFFFFF",
    },
]


def build_html(t):
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  width: 1440px; height: 900px; overflow: hidden;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  background: {t['bg']}; color: {t['text']};
  font-feature-settings: "cv02", "cv03", "cv04", "cv11";
  display: flex; flex-direction: column;
}}
.tnum {{ font-variant-numeric: tabular-nums; }}

/* Subtle preview banner so Elif can compare options easily */
.preview-ribbon {{
  height: 34px; background: {t['logo_bg']}; color: {t['logo_fg']};
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 24px; font-size: 11px; font-weight: 700; letter-spacing: 0.7px;
}}

.shell {{ flex: 1; display: flex; overflow: hidden; }}

/* Sidebar — clean, calm, editorial */
.sidebar {{
  width: 244px; background: {t['sidebar_bg']};
  border-right: 1px solid {t['border']};
  padding: 24px 16px; display: flex; flex-direction: column;
}}
.brand {{
  display: flex; align-items: center; gap: 11px; padding: 0 8px 24px;
}}
.logo-mark {{
  width: 34px; height: 34px; border-radius: 9px;
  background: {t['logo_bg']}; color: {t['logo_fg']};
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-size: 16px; letter-spacing: -0.5px;
}}
.brand-txt {{ font-size: 15px; font-weight: 800; letter-spacing: -0.3px; }}
.brand-sub {{ font-size: 11px; color: {t['text_muted']}; font-weight: 500; }}

.nav-sec {{
  font-size: 10.5px; font-weight: 600; color: {t['text_muted']};
  text-transform: uppercase; letter-spacing: 0.8px; padding: 8px 10px 6px;
}}
.nav-item {{
  display: flex; align-items: center; gap: 11px;
  padding: 10px 12px; border-radius: 10px; margin-bottom: 3px;
  font-size: 13.5px; font-weight: 500; color: {t['text_sec']};
}}
.nav-item.active {{
  background: {t['accent_soft']}; color: {t['accent']}; font-weight: 700;
}}
.nav-item.active svg {{ stroke: {t['accent']}; }}

.sidebar-footer {{
  margin-top: auto; border-top: 1px solid {t['border']}; padding-top: 16px;
  display: flex; align-items: center; gap: 10px; padding-left: 6px;
}}
.avatar {{
  width: 34px; height: 34px; border-radius: 50%;
  background: {t['subcard_bg']}; border: 1px solid {t['border']};
  display: flex; align-items: center; justify-content: center;
  font-size: 12px; font-weight: 700; color: {t['text']};
}}

/* Main Workspace */
.main {{
  flex: 1; padding: 26px 34px; display: flex; flex-direction: column; gap: 20px; overflow: hidden;
}}
.topbar {{
  display: flex; align-items: center; justify-content: space-between;
}}
.greeting {{ font-size: 24px; font-weight: 700; letter-spacing: -0.6px; }}
.date-sub {{ font-size: 13px; color: {t['text_sec']}; margin-top: 3px; }}

.top-actions {{ display: flex; align-items: center; gap: 10px; }}
.seg-control {{
  display: flex; background: {t['card_bg']}; border: 1px solid {t['border']};
  border-radius: 10px; padding: 3px; gap: 2px;
}}
.seg {{ padding: 6px 13px; border-radius: 7px; font-size: 12.5px; font-weight: 600; color: {t['text_sec']}; }}
.seg.on {{ background: {t['text']}; color: {t['card_bg']}; }}
.icon-btn {{
  width: 38px; height: 38px; border-radius: 10px;
  background: {t['card_bg']}; border: 1px solid {t['border']};
  display: flex; align-items: center; justify-content: center; color: {t['text_sec']};
}}
.primary-btn {{
  background: {t['accent']}; color: {t['accent_text']};
  padding: 10px 16px; border-radius: 10px; font-size: 13px; font-weight: 600;
  display: inline-flex; align-items: center; gap: 7px;
}}

/* Cards */
.card {{
  background: {t['card_bg']}; border: 1px solid {t['border']};
  border-radius: 16px; padding: 20px 22px; box-shadow: {t['shadow']};
}}
.card-head {{
  display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px;
}}
.card-label {{
  font-size: 13px; font-weight: 600; color: {t['text_sec']};
  display: flex; align-items: center; gap: 7px;
}}
.pill {{
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 11.5px; font-weight: 600; padding: 4px 10px; border-radius: 999px;
}}
.pill-accent {{ background: {t['accent_soft']}; color: {t['accent']}; }}
.pill-green {{ background: {t['secondary_soft']}; color: {t['secondary']}; }}
.pill-warm {{ background: {t['warm_soft']}; color: {t['warm']}; }}
.pill-water {{ background: {t['water_soft']}; color: {t['water']}; }}

.grid {{ display: grid; gap: 18px; }}
.bar-track {{ height: 7px; border-radius: 999px; background: {t['track']}; overflow: hidden; }}
.bar-fill {{ height: 100%; border-radius: 999px; }}

/* Meal list rows */
.log-row {{
  display: flex; align-items: center; justify-content: space-between;
  padding: 11px 0; border-bottom: 1px solid {t['border']};
}}
.log-row:last-child {{ border-bottom: none; padding-bottom: 0; }}
.log-title {{ font-size: 13.5px; font-weight: 600; color: {t['text']}; }}
.log-meta {{ font-size: 12px; color: {t['text_muted']}; margin-top: 2px; }}
.log-kcal {{ font-size: 13.5px; font-weight: 700; text-align: right; }}
.log-prot {{ font-size: 11.5px; color: {t['text_sec']}; text-align: right; }}

/* Quick NLP Input */
.input-box {{
  display: flex; align-items: center; gap: 10px;
  background: {t['subcard_bg']}; border: 1.5px solid {t['border']};
  border-radius: 12px; padding: 10px 12px 10px 15px;
}}
.input-text {{ flex: 1; font-size: 13.5px; color: {t['text']}; font-weight: 500; }}
.chip-row {{ display: flex; gap: 10px; margin-top: 12px; }}
.food-chip {{
  flex: 1; background: {t['subcard_bg']}; border: 1px solid {t['border']};
  border-radius: 11px; padding: 11px 13px;
}}
</style>
</head>
<body>
  <div class="preview-ribbon">
    <span>{t['label']}</span>
    <span>GERÇEK TİCARİ ÜRÜN DİLİ • SIFIR EMOJİ • SIFIR NEON GRADYAN</span>
  </div>
  <div class="shell">
    <!-- SIDEBAR -->
    <aside class="sidebar">
      <div class="brand">
        <div class="logo-mark">N</div>
        <div>
          <div class="brand-txt">Nexus Fit</div>
          <div class="brand-sub">Beslenme &amp; Antrenman</div>
        </div>
      </div>

      <div class="nav-sec">Genel Bakış</div>
      <div class="nav-item active">{ICONS['home']} Bugün</div>
      <div class="nav-item">{ICONS['dumbbell']} Antrenman</div>
      <div class="nav-item">{ICONS['chef']} Mutfağım &amp; Tarifler</div>
      <div class="nav-item">{ICONS['bag']} Alışveriş Sepeti</div>
      <div class="nav-item">{ICONS['pill']} Takviyeler</div>

      <div class="nav-sec" style="margin-top:12px;">Hesap</div>
      <div class="nav-item">{ICONS['user']} Profil &amp; Kısıtlar</div>

      <div class="sidebar-footer">
        <div class="avatar">EK</div>
        <div>
          <div style="font-size:13px; font-weight:700;">Elif Kavak</div>
          <div style="font-size:11.5px; color:{t['text_muted']};">Kas Kazanımı • 59.5 kg</div>
        </div>
      </div>
    </aside>

    <!-- MAIN -->
    <main class="main">
      <div class="topbar">
        <div>
          <div class="greeting">İyi akşamlar, Elif</div>
          <div class="date-sub">Perşembe, 17 Aralık • Üst Vücut Günü tamamlandı, akşam hedefin güncellendi.</div>
        </div>
        <div class="top-actions">
          <div class="seg-control">
            <div class="seg on">Bugün</div>
            <div class="seg">Bu Hafta</div>
            <div class="seg">Aylık</div>
          </div>
          <div class="icon-btn">{ICONS['bell']}</div>
          <div class="primary-btn">{ICONS['plus']} Öğün Ekle</div>
        </div>
      </div>

      <!-- TOP METRICS ROW -->
      <div class="grid" style="grid-template-columns: 1.55fr 1fr 1fr 1.15fr;">
        <!-- Calorie Balance Hero Card -->
        <div class="card" style="display:flex; align-items:center; gap:22px;">
          <svg width="136" height="136" viewBox="0 0 150 150" style="flex-shrink:0;">
            <circle cx="75" cy="75" r="60" stroke="{t['track']}" stroke-width="11" fill="none"/>
            <circle cx="75" cy="75" r="60" stroke="{t['accent']}" stroke-width="11" fill="none"
                    stroke-dasharray="377" stroke-dashoffset="118" stroke-linecap="round" transform="rotate(-90 75 75)"/>
            <text x="75" y="72" text-anchor="middle" fill="{t['text']}" font-size="25" font-weight="800" font-family="Inter">905</text>
            <text x="75" y="91" text-anchor="middle" fill="{t['text_muted']}" font-size="11" font-weight="600" font-family="Inter">kcal kaldı</text>
          </svg>
          <div style="flex:1; display:flex; flex-direction:column; gap:8px;">
            <div style="font-size:12px; font-weight:600; color:{t['text_muted']}; text-transform:uppercase; letter-spacing:0.6px;">Günlük Kalori Dengesi</div>
            <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:{t['text_sec']};">Temel Hedef</span><b>2.380 kcal</b></div>
            <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:{t['warm']};">Antrenman Eforu</span><b style="color:{t['warm']};">+465 kcal</b></div>
            <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px; border-top:1px solid {t['border']}; padding-top:7px;"><span style="color:{t['text_sec']};">Toplam Kota</span><b>2.845 kcal</b></div>
            <div class="tnum" style="display:flex; justify-content:space-between; font-size:13px;"><span style="color:{t['text_sec']};">Alınan</span><b>1.940 kcal</b></div>
          </div>
        </div>

        <!-- Active Workout Card -->
        <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div class="card-head" style="margin-bottom:4px;">
            <span class="card-label">{ICONS['flame']} Antrenman</span>
            <span class="pill pill-warm">Zorluk 8/10</span>
          </div>
          <div>
            <div class="tnum" style="font-size:30px; font-weight:800; letter-spacing:-0.8px;">+465 <span style="font-size:14px; font-weight:600; color:{t['text_muted']};">kcal</span></div>
            <div style="font-size:12.5px; color:{t['text_sec']}; margin-top:4px;">Üst Vücut A • 55 dakika</div>
          </div>
          <div style="background:{t['warm_soft']}; color:{t['warm']}; border-radius:10px; padding:9px 11px; font-size:11.8px; font-weight:600;">
            Toparlanma için protein hedefin +16 g artırıldı.
          </div>
        </div>

        <!-- Hydration Card -->
        <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div class="card-head" style="margin-bottom:4px;">
            <span class="card-label">{ICONS['droplet']} Su Takibi</span>
            <span class="pill pill-water">%79</span>
          </div>
          <div>
            <div class="tnum" style="font-size:28px; font-weight:800; letter-spacing:-0.8px;">2,75 <span style="font-size:14px; font-weight:600; color:{t['text_muted']};">/ 3,50 L</span></div>
            <div class="bar-track" style="margin-top:10px;"><div class="bar-fill" style="width:79%; background:{t['water']};"></div></div>
          </div>
          <div style="display:flex; align-items:center; justify-content:space-between; background:{t['water_soft']}; color:{t['water']}; border-radius:10px; padding:8px 11px; font-size:11.5px; font-weight:600;">
            <span>Kreatin (+500 ml) dahil</span>
            <span style="font-weight:800;">+250 ml</span>
          </div>
        </div>

        <!-- Macros Card -->
        <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
          <div class="card-head" style="margin-bottom:6px;">
            <span class="card-label">Makro Hedefleri</span>
          </div>
          <div style="display:flex; flex-direction:column; gap:11px;">
            <div>
              <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:{t['text_sec']}; font-weight:500;">Protein</span><b>114 / 135 g</b></div>
              <div class="bar-track"><div class="bar-fill" style="width:84%; background:{t['accent']};"></div></div>
            </div>
            <div>
              <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:{t['text_sec']}; font-weight:500;">Karbonhidrat</span><b>228 / 345 g</b></div>
              <div class="bar-track"><div class="bar-fill" style="width:66%; background:{t['warm']};"></div></div>
            </div>
            <div>
              <div class="tnum" style="display:flex; justify-content:space-between; font-size:12.5px; margin-bottom:5px;"><span style="color:{t['text_sec']}; font-weight:500;">Yağ</span><b>58 / 76 g</b></div>
              <div class="bar-track"><div class="bar-fill" style="width:76%; background:{t['secondary']};"></div></div>
            </div>
          </div>
        </div>
      </div>

      <!-- BOTTOM TWO-COLUMN AREA -->
      <div class="grid" style="grid-template-columns: 1.32fr 1fr; flex: 1;">
        <!-- Left: Quick Natural Meal Entry + Tonight's Pantry Suggestion -->
        <div style="display:flex; flex-direction:column; gap:18px;">
          <div class="card">
            <div class="card-head">
              <span class="card-label" style="color:{t['text']}; font-size:14.5px; font-weight:700;">Hızlı Öğün Ekle</span>
              <span style="font-size:12px; color:{t['text_muted']};">Ne yediğini günlük dilde yaz, gerisini biz hesaplayalım</span>
            </div>
            <div class="input-box">
              <span style="color:{t['text_muted']}; display:flex;">{ICONS['mic']}</span>
              <div class="input-text">180g ızgara tavuk göğsü, 1 tabak bulgur pilavı ve 1 ölçek whey</div>
              <div class="primary-btn" style="padding:8px 14px; font-size:12.5px;">Kaydet</div>
            </div>
            <div class="chip-row">
              <div class="food-chip">
                <div style="font-size:12.5px; font-weight:700;">Izgara Tavuk Göğsü</div>
                <div style="font-size:11.5px; color:{t['text_muted']}; margin-top:2px;">180 g • 297 kcal</div>
                <div style="font-size:11.5px; color:{t['accent']}; font-weight:700; margin-top:5px;">55,8 g protein</div>
              </div>
              <div class="food-chip">
                <div style="font-size:12.5px; font-weight:700;">Bulgur Pilavı</div>
                <div style="font-size:11.5px; color:{t['text_muted']}; margin-top:2px;">1 tabak • 240 kcal</div>
                <div style="font-size:11.5px; color:{t['text_sec']}; font-weight:600; margin-top:5px;">7,2 g protein</div>
              </div>
              <div class="food-chip">
                <div style="font-size:12.5px; font-weight:700;">Whey İzole</div>
                <div style="font-size:11.5px; color:{t['text_muted']}; margin-top:2px;">1 ölçek • 118 kcal</div>
                <div style="font-size:11.5px; color:{t['secondary']}; font-weight:700; margin-top:5px;">25,0 g protein</div>
              </div>
            </div>
          </div>

          <!-- Tonight's Pantry Recipe Suggestion Card -->
          <div class="card" style="flex:1; display:flex; align-items:center; justify-content:space-between; gap:18px;">
            <div style="display:flex; flex-direction:column; gap:7px;">
              <div style="display:flex; align-items:center; gap:8px;">
                <span class="pill pill-green">{ICONS['shield']} Laktozsuz &amp; Fıstıksız</span>
                <span class="pill pill-accent">Dolabındakilerle %88 uyumlu</span>
              </div>
              <div style="font-size:16.5px; font-weight:700; letter-spacing:-0.3px;">Akşam Önerisi: Tavuklu Sebzeli Sote</div>
              <div style="font-size:12.5px; color:{t['text_sec']};">25 dk hazırlık • 540 kcal • 44 g protein • Kalan makrona tam uyuyor, sadece 1 eksik malzeme.</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:flex-end; gap:8px; flex-shrink:0;">
              <div class="primary-btn" style="padding:10px 16px;">Tarife Git {ICONS['arrow']}</div>
              <span style="font-size:11.5px; color:{t['secondary']}; font-weight:600;">Bu hafta sepette 148 ₺ tasarruf</span>
            </div>
          </div>
        </div>

        <!-- Right: Today's Activity & Meal Timeline -->
        <div class="card" style="display:flex; flex-direction:column;">
          <div class="card-head">
            <span class="card-label" style="color:{t['text']}; font-size:14.5px; font-weight:700;">Bugünün Günlüğü</span>
            <span style="font-size:12px; font-weight:600; color:{t['accent']};">Tümünü Gör</span>
          </div>
          <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
            <div class="log-row">
              <div><div class="log-title">Yulaf, 3 Yumurta ve Muz</div><div class="log-meta">Kahvaltı • 08:30</div></div>
              <div class="tnum"><div class="log-kcal">540 kcal</div><div class="log-prot">32 g protein</div></div>
            </div>
            <div class="log-row">
              <div><div class="log-title">Mercimek Çorbası &amp; Pirinç Pilavı</div><div class="log-meta">Öğle Yemeği • 13:15 • Ev tarifi</div></div>
              <div class="tnum"><div class="log-kcal">620 kcal</div><div class="log-prot">24 g protein</div></div>
            </div>
            <div class="log-row">
              <div>
                <div class="log-title" style="color:{t['warm']};">Üst Vücut A Antrenmanı</div>
                <div class="log-meta">17:45 • Yeni Bench Press 1RM: 68,3 kg</div>
              </div>
              <div class="tnum"><div class="log-kcal" style="color:{t['warm']};">+465 kcal</div><div class="log-prot">14.820 kg hacim</div></div>
            </div>
            <div class="log-row">
              <div><div class="log-title">Kreatin (5 g) + Whey İzole</div><div class="log-meta">Takviye • 18:50 • Su hedefi +500 ml</div></div>
              <div class="tnum"><div class="log-kcal">118 kcal</div><div class="log-prot" style="color:{t['secondary']};">+25 g protein</div></div>
            </div>
            <div class="log-row">
              <div><div class="log-title">Izgara Tavuk &amp; Bulgur Pilavı</div><div class="log-meta">Akşam • 20:10</div></div>
              <div class="tnum"><div class="log-kcal">537 kcal</div><div class="log-prot">63 g protein</div></div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</body>
</html>"""


for theme in THEMES:
    name = theme["file"]
    hpath = os.path.join(HTML_DIR, f"{name}.html")
    ppath = os.path.join(OUT_DIR, f"{name}.png")
    with open(hpath, "w", encoding="utf-8") as f:
        f.write(build_html(theme))
    cmd = [
        CHROME_PATH, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--force-device-scale-factor=2", "--window-size=1440,900",
        f"--screenshot={ppath}", f"file:///{hpath.replace(os.sep, '/')}"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("ERROR", name, res.stderr)
    else:
        # Also copy to artifact directory so we can embed in a visual comparison artifact!
        shutil.copy2(ppath, os.path.join(ARTIFACT_DIR, f"{name}.png"))
        print(f"OK {ppath} ({os.path.getsize(ppath)//1024} KB)")
