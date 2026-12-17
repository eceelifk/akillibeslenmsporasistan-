"""
BLG403 - NEXUS FIT AI | 6 Profesyonel Dark-Violet Gym React UI Mockup Üreticisi
HTML/CSS/SVG -> Headless Chrome 2x Retina PNG (1440x900)
"""

import os
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DIR = os.path.abspath("design/mockups")
HTML_DIR = os.path.abspath("design/mockups_html")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1440px; height: 900px; overflow: hidden;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  background: #090A12;
  color: #F8FAFC;
  position: relative;
}
.bg-glow {
  position: absolute; inset: 0; pointer-events: none; z-index: 0;
  background:
    radial-gradient(circle at 12% 8%, rgba(124, 58, 237, 0.24), transparent 38%),
    radial-gradient(circle at 88% 12%, rgba(168, 85, 247, 0.16), transparent 36%),
    radial-gradient(circle at 55% 95%, rgba(236, 72, 153, 0.10), transparent 40%);
}
.app-shell {
  position: relative; z-index: 1;
  display: flex; width: 100%; height: 100%;
}
/* Browser top chrome bar */
.window-frame {
  position: relative; z-index: 1;
  width: 100%; height: 100%;
  display: flex; flex-direction: column;
}
.browser-bar {
  height: 36px; background: #0D0F1A;
  border-bottom: 1px solid rgba(168, 85, 247, 0.16);
  display: flex; align-items: center; padding: 0 16px; gap: 14px;
}
.dots { display: flex; gap: 7px; }
.dot { width: 11px; height: 11px; border-radius: 50%; }
.dot.r { background: #F43F5E; } .dot.y { background: #F59E0B; } .dot.g { background: #10B981; }
.url-pill {
  background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.07);
  border-radius: 8px; padding: 4px 14px; font-size: 11.5px; color: #94A3B8;
  font-family: 'JetBrains Mono', monospace; flex: 0 0 420px;
}
.url-pill span { color: #C4B5FD; }
.tech-pill {
  margin-left: auto; font-size: 10.5px; font-weight: 700; color: #C4B5FD;
  background: rgba(124, 58, 237, 0.18); border: 1px solid rgba(139, 92, 246, 0.35);
  padding: 3px 10px; border-radius: 999px; letter-spacing: 0.4px;
}
.workspace { flex: 1; display: flex; overflow: hidden; }

/* Sidebar */
.sidebar {
  width: 248px; background: rgba(14, 16, 28, 0.92);
  border-right: 1px solid rgba(168, 85, 247, 0.14);
  padding: 22px 16px; display: flex; flex-direction: column;
}
.brand {
  display: flex; align-items: center; gap: 12px; padding: 0 6px 20px 6px;
  border-bottom: 1px solid rgba(255,255,255,0.06); margin-bottom: 18px;
}
.brand-logo {
  width: 40px; height: 40px; border-radius: 12px;
  background: linear-gradient(135deg, #7C3AED 0%, #C026D3 100%);
  display: flex; align-items: center; justify-content: center;
  font-weight: 800; font-size: 19px; color: white;
  box-shadow: 0 0 22px rgba(124, 58, 237, 0.55);
}
.brand-name { font-size: 16px; font-weight: 800; letter-spacing: 0.4px; color: #FFF; }
.brand-sub { font-size: 10px; font-weight: 700; color: #A78BFA; letter-spacing: 1px; }

.nav-label {
  font-size: 10px; font-weight: 700; color: #64748B; text-transform: uppercase;
  letter-spacing: 1.1px; padding: 6px 10px 8px;
}
.nav-item {
  display: flex; align-items: center; gap: 11px;
  padding: 11px 12px; border-radius: 12px; margin-bottom: 5px;
  font-size: 13px; font-weight: 600; color: #94A3B8;
  border: 1px solid transparent;
}
.nav-item.active {
  background: linear-gradient(135deg, rgba(124, 58, 237, 0.28), rgba(192, 38, 211, 0.16));
  color: #FFFFFF; border-color: rgba(168, 85, 247, 0.45);
  box-shadow: 0 6px 20px rgba(124, 58, 237, 0.18);
}
.nav-icon { width: 20px; text-align: center; font-size: 15px; }
.nav-dot {
  margin-left: auto; width: 7px; height: 7px; border-radius: 50%; background: #A855F7;
  box-shadow: 0 0 10px #A855F7;
}
.sidebar-card {
  margin-top: auto; background: linear-gradient(160deg, rgba(124, 58, 237, 0.16), rgba(15, 23, 42, 0.7));
  border: 1px solid rgba(168, 85, 247, 0.28); border-radius: 14px; padding: 14px;
}
.user-row { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.avatar {
  width: 36px; height: 36px; border-radius: 50%;
  background: linear-gradient(135deg, #8B5CF6, #EC4899);
  display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 13px;
}
.u-name { font-size: 13px; font-weight: 700; color: #FFF; }
.u-goal { font-size: 10.5px; color: #C4B5FD; }
.sync-pill {
  display: inline-flex; align-items: center; gap: 6px; font-size: 10px; font-weight: 700;
  color: #34D399; background: rgba(16, 185, 129, 0.14); border: 1px solid rgba(16, 185, 129, 0.3);
  padding: 4px 8px; border-radius: 8px; width: 100%; justify-content: center;
}

/* Main Content */
.main {
  flex: 1; padding: 22px 28px; display: flex; flex-direction: column; gap: 18px; overflow: hidden;
}
.topbar {
  display: flex; align-items: center; justify-content: space-between;
}
.page-title { font-size: 23px; font-weight: 800; letter-spacing: -0.4px; }
.page-title span {
  background: linear-gradient(90deg, #A855F7, #EC4899);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.page-sub { font-size: 12.5px; color: #94A3B8; margin-top: 2px; }
.top-badges { display: flex; gap: 9px; align-items: center; }

/* Cards & Badges */
.card {
  background: rgba(18, 20, 34, 0.88);
  border: 1px solid rgba(168, 85, 247, 0.16);
  border-radius: 18px; padding: 18px 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.32);
}
.card.violet-highlight {
  background: linear-gradient(145deg, rgba(124, 58, 237, 0.20), rgba(18, 20, 34, 0.94));
  border-color: rgba(168, 85, 247, 0.42);
}
.card-title {
  font-size: 14px; font-weight: 700; color: #F1F5F9;
  display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;
}
.badge {
  display: inline-flex; align-items: center; gap: 5px;
  padding: 4px 10px; border-radius: 999px; font-size: 10.5px; font-weight: 700;
  letter-spacing: 0.3px;
}
.b-violet { background: rgba(124,58,237,0.2); color: #C4B5FD; border: 1px solid rgba(139,92,246,0.4); }
.b-pink { background: rgba(236,72,153,0.18); color: #F9A8D4; border: 1px solid rgba(236,72,153,0.4); }
.b-emerald { background: rgba(16,185,129,0.16); color: #34D399; border: 1px solid rgba(16,185,129,0.38); }
.b-cyan { background: rgba(6,182,212,0.16); color: #67E8F9; border: 1px solid rgba(6,182,212,0.38); }
.b-amber { background: rgba(245,158,11,0.16); color: #FCD34D; border: 1px solid rgba(245,158,11,0.38); }
.b-rose { background: rgba(244,63,94,0.16); color: #FDA4AF; border: 1px solid rgba(244,63,94,0.38); }

.btn-primary {
  background: linear-gradient(135deg, #7C3AED 0%, #A855F7 55%, #C026D3 100%);
  color: #FFF; font-weight: 700; font-size: 12.5px; border: none;
  padding: 10px 18px; border-radius: 12px; display: inline-flex; align-items: center; gap: 7px;
  box-shadow: 0 6px 20px rgba(124, 58, 237, 0.4);
}
.btn-ghost {
  background: rgba(139, 92, 246, 0.12); color: #DDD6FE; font-weight: 600; font-size: 12px;
  border: 1px solid rgba(139, 92, 246, 0.35); padding: 8px 14px; border-radius: 10px;
  display: inline-flex; align-items: center; gap: 6px;
}
.grid { display: grid; gap: 16px; }
.g-2 { grid-template-columns: 1fr 1fr; }
.g-3 { grid-template-columns: 1fr 1fr 1fr; }
.g-4 { grid-template-columns: repeat(4, 1fr); }
.mono { font-family: 'JetBrains Mono', monospace; }
.muted { color: #94A3B8; }
.bar-bg { height: 8px; border-radius: 999px; background: rgba(255,255,255,0.08); overflow: hidden; }
.bar-fill { height: 100%; border-radius: 999px; }
table { width: 100%; border-collapse: collapse; font-size: 12px; }
th { text-align: left; color: #94A3B8; font-weight: 700; padding: 8px 10px; border-bottom: 1px solid rgba(255,255,255,0.08); font-size: 11px; text-transform: uppercase; letter-spacing: 0.5px; }
td { padding: 9px 10px; border-bottom: 1px solid rgba(255,255,255,0.05); color: #E2E8F0; }
"""


def sidebar_html(active_key):
    items = [
        ("dash", "⚡", "Biyometrik Kokpit"),
        ("gym", "🏋️", "GymFit Studio & 1RM"),
        ("pantry", "🥘", "Akıllı Mutfak (RAG)"),
        ("cart", "🛒", "ILP Pazar Sepeti"),
        ("supp", "💊", "Supplement & Analitik"),
        ("profile", "🧬", "Profil & Alerjenler"),
    ]
    nav_html = ""
    for k, icon, label in items:
        cls = "nav-item active" if k == active_key else "nav-item"
        dot = '<span class="nav-dot"></span>' if k == active_key else ""
        nav_html += f'<div class="{cls}"><span class="nav-icon">{icon}</span>{label}{dot}</div>'

    return f"""
    <aside class="sidebar">
      <div class="brand">
        <div class="brand-logo">N</div>
        <div>
          <div class="brand-name">NEXUS FIT AI</div>
          <div class="brand-sub">ATHLETE OS • v1.0</div>
        </div>
      </div>
      <div class="nav-label">Ana Modüller</div>
      {nav_html}
      <div class="sidebar-card">
        <div class="user-row">
          <div class="avatar">EK</div>
          <div>
            <div class="u-name">Elif Kavak</div>
            <div class="u-goal">Hipertrofi • 2.485 kcal</div>
          </div>
        </div>
        <div class="sync-pill">● Spring Boot API • 42 ms</div>
      </div>
    </aside>
    """


def wrap_page(route, active_key, main_inner, show_sidebar=True):
    sb = sidebar_html(active_key) if show_sidebar else ""
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<style>{BASE_CSS}</style>
</head>
<body>
  <div class="bg-glow"></div>
  <div class="window-frame">
    <div class="browser-bar">
      <div class="dots"><div class="dot r"></div><div class="dot y"></div><div class="dot g"></div></div>
      <div class="url-pill">https://app.nexusfit.local/<span>{route}</span></div>
      <div class="tech-pill">React 18 + TypeScript • Java Spring Boot API • SQLite + ChromaDB</div>
    </div>
    <div class="workspace">
      {sb}
      <main class="main">{main_inner}</main>
    </div>
  </div>
</body>
</html>"""


# ==============================================================================
# SCREEN 1: ONBOARDING, METABOLIC PROFILING & ALLERGEN SAFETY LAYER
# ==============================================================================
screen_1 = wrap_page("onboarding/profile", "profile", """
  <div class="topbar">
    <div>
      <div class="page-title">Biyometrik Profil & <span>Alerjen Güvenlik Kurulumu</span></div>
      <div class="page-sub">Mifflin-St Jeor metabolik profilleme, spor geçmişi ve %0 ihlal garantili sağlık kısıtı katmanı</div>
    </div>
    <div class="top-badges">
      <span class="badge b-violet">JWT OAuth2 Güvenli Oturum</span>
      <span class="badge b-emerald">🛡️ Alerjen Kalkanı Aktif</span>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.35fr 1fr; flex: 1;">
    <div class="card" style="display:flex; flex-direction:column; gap:14px;">
      <div class="card-title">🧬 1. Fizyolojik Parametreler & Fitness Hedefi <span class="badge b-violet">Adım 2 / 3</span></div>
      <div class="grid g-2" style="gap:12px;">
        <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(168,85,247,0.22); border-radius:12px; padding:11px 14px;">
          <div style="font-size:10.5px; color:#94A3B8; margin-bottom:4px;">BOY (CM)</div>
          <div style="font-size:20px; font-weight:800;">168 <span style="font-size:12px; color:#A78BFA;">cm</span></div>
        </div>
        <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(168,85,247,0.22); border-radius:12px; padding:11px 14px;">
          <div style="font-size:10.5px; color:#94A3B8; margin-bottom:4px;">VÜCUT AĞIRLIĞI (KG)</div>
          <div style="font-size:20px; font-weight:800;">59.5 <span style="font-size:12px; color:#A78BFA;">kg</span></div>
        </div>
        <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(168,85,247,0.22); border-radius:12px; padding:11px 14px;">
          <div style="font-size:10.5px; color:#94A3B8; margin-bottom:4px;">YAŞ & BİYOLOJİK CİNSİYET</div>
          <div style="font-size:16px; font-weight:700;">22 Yaş • Kadın</div>
        </div>
        <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(168,85,247,0.22); border-radius:12px; padding:11px 14px;">
          <div style="font-size:10.5px; color:#94A3B8; margin-bottom:4px;">EKİPMAN & ANTRENMAN ORTAMI</div>
          <div style="font-size:15px; font-weight:700; color:#C4B5FD;">Tam Donanımlı Spor Salonu (4 Gün)</div>
        </div>
      </div>

      <div style="font-size:12px; font-weight:700; color:#CBD5E1; margin-top:2px;">Fizyolojik Hedef Seçimi</div>
      <div class="grid g-3" style="gap:10px;">
        <div style="background:linear-gradient(135deg, rgba(124,58,237,0.32), rgba(192,38,211,0.18)); border:1.5px solid #A855F7; border-radius:13px; padding:12px;">
          <div style="font-size:12.5px; font-weight:800; color:#FFF;">💪 Kas Hipertrofisi</div>
          <div style="font-size:10.5px; color:#DDD6FE; margin-top:4px;">Clean Bulk (+250 kcal)<br>2.0 g/kg Protein</div>
        </div>
        <div style="background:rgba(255,255,255,0.025); border:1px solid rgba(255,255,255,0.08); border-radius:13px; padding:12px;">
          <div style="font-size:12.5px; font-weight:700; color:#CBD5E1;">🔥 Yağ Yakımı</div>
          <div style="font-size:10.5px; color:#94A3B8; margin-top:4px;">Definasyon (-400 kcal)<br>2.2 g/kg Protein</div>
        </div>
        <div style="background:rgba(255,255,255,0.025); border:1px solid rgba(255,255,255,0.08); border-radius:13px; padding:12px;">
          <div style="font-size:12.5px; font-weight:700; color:#CBD5E1;">⚡ Kondisyon</div>
          <div style="font-size:10.5px; color:#94A3B8; margin-top:4px;">Ağırlık Koruma (TDEE)<br>1.6 g/kg Protein</div>
        </div>
      </div>

      <div style="font-size:12px; font-weight:700; color:#CBD5E1; margin-top:4px;">🛡️ Alerjen Güvenlik Katmanı & Sağlık Kısıtları (Ön Filtreleme)</div>
      <div style="display:flex; flex-wrap:wrap; gap:8px;">
        <span class="badge b-rose" style="padding:7px 12px; font-size:11.5px;">✕ Laktoz / Süt Ürünleri (Aktif)</span>
        <span class="badge b-rose" style="padding:7px 12px; font-size:11.5px;">✕ Yer Fıstığı / Kuruyemiş (Aktif)</span>
        <span class="badge" style="background:rgba(255,255,255,0.04); color:#94A3B8; border:1px solid rgba(255,255,255,0.1); padding:7px 12px;">+ Gluten</span>
        <span class="badge" style="background:rgba(255,255,255,0.04); color:#94A3B8; border:1px solid rgba(255,255,255,0.1); padding:7px 12px;">+ Yumurta</span>
        <span class="badge" style="background:rgba(255,255,255,0.04); color:#94A3B8; border:1px solid rgba(255,255,255,0.1); padding:7px 12px;">+ Susam</span>
        <span class="badge" style="background:rgba(255,255,255,0.04); color:#94A3B8; border:1px solid rgba(255,255,255,0.1); padding:7px 12px;">+ Deniz Ürünleri</span>
        <span class="badge" style="background:rgba(255,255,255,0.04); color:#94A3B8; border:1px solid rgba(255,255,255,0.1); padding:7px 12px;">+ Soya</span>
      </div>

      <div style="margin-top:auto; display:flex; justify-content:space-between; align-items:center; padding-top:10px; border-top:1px solid rgba(255,255,255,0.06);">
        <span style="font-size:11.5px; color:#94A3B8;">🔒 KVKK uyumlu şifreli SQLite yerel depolama</span>
        <div class="btn-primary">Profili Kaydet & Metabolik Hedefleri Hesapla →</div>
      </div>
    </div>

    <div style="display:flex; flex-direction:column; gap:16px;">
      <div class="card violet-highlight">
        <div class="card-title">📊 Anlık Mifflin-St Jeor Çıktısı <span class="badge b-emerald">%100 Tutarlılık</span></div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-bottom:14px;">
          <div style="background:rgba(9,10,18,0.65); border-radius:14px; padding:14px; border:1px solid rgba(168,85,247,0.22);">
            <div style="font-size:11px; color:#94A3B8;">Bazal Metabolizma (BMR)</div>
            <div style="font-size:26px; font-weight:800; color:#FFF; margin-top:4px;">1.374 <span style="font-size:12px; color:#A78BFA;">kcal</span></div>
          </div>
          <div style="background:rgba(9,10,18,0.65); border-radius:14px; padding:14px; border:1px solid rgba(168,85,247,0.22);">
            <div style="font-size:11px; color:#94A3B8;">Günlük Harcama (TDEE)</div>
            <div style="font-size:26px; font-weight:800; color:#C4B5FD; margin-top:4px;">2.130 <span style="font-size:12px; color:#A78BFA;">kcal</span></div>
          </div>
        </div>
        <div style="background:rgba(124,58,237,0.18); border:1px solid rgba(168,85,247,0.4); border-radius:14px; padding:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
              <div style="font-size:11px; color:#DDD6FE;">TEMEL GÜNLÜK HEDEF (CLEAN BULK)</div>
              <div style="font-size:30px; font-weight:800; color:#FFF;">2.380 <span style="font-size:14px; color:#C4B5FD;">kcal / gün</span></div>
            </div>
            <div style="text-align:right;">
              <div style="font-size:11px; color:#67E8F9; font-weight:700;">Protein: 119 g</div>
              <div style="font-size:11px; color:#FCD34D; font-weight:700;">Karb: 312 g</div>
              <div style="font-size:11px; color:#34D399; font-weight:700;">Yağ: 72 g</div>
            </div>
          </div>
        </div>
      </div>

      <div class="card" style="flex:1; display:flex; flex-direction:column; gap:10px;">
        <div class="card-title">🛡️ Güvenlik Katmanı Etki Özeti <span class="badge b-emerald">%0 Alerjen İhlali</span></div>
        <div style="font-size:12px; color:#CBD5E1; line-height:1.55;">
          Seçtiğiniz <b>Laktoz</b> ve <b>Kuruyemiş</b> kısıtları Spring Boot <span class="mono" style="color:#C4B5FD;">AllergenGuardService</span> tarafından ChromaDB vektör araması <i>öncesinde</i> sert filtre (hard-constraint) olarak uygulanır.
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:4px;">
          <div style="background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.28); border-radius:12px; padding:12px;">
            <div style="font-size:11px; color:#6EE7B7;">Güvenli Türk Tarifi</div>
            <div style="font-size:22px; font-weight:800; color:#34D399;">1.064 <span style="font-size:11px; font-weight:600;">/ 3.320</span></div>
          </div>
          <div style="background:rgba(244,63,94,0.1); border:1px solid rgba(244,63,94,0.28); border-radius:12px; padding:12px;">
            <div style="font-size:11px; color:#FDA4AF;">Otomatik Engellenen</div>
            <div style="font-size:22px; font-weight:800; color:#FB7185;">2.256 <span style="font-size:11px; font-weight:600;">tarif</span></div>
          </div>
        </div>
        <div style="margin-top:auto; font-size:11px; color:#94A3B8; background:rgba(255,255,255,0.03); padding:10px 12px; border-radius:10px;">
          💡 <b>Haftalık Bütçe Tavanı:</b> <span style="color:#FFF; font-weight:700;">650 ₺</span> (ILP Sepet Optimizasyonu için varsayılan kısıt)
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 2: BIOMETRIC COCKPIT (DASHBOARD, CLOSED-LOOP SYNC & NLP MEAL LOGGING)
# ==============================================================================
screen_2 = wrap_page("dashboard", "dash", """
  <div class="topbar">
    <div>
      <div class="page-title">Biyometrik Kokpit & <span>Kapalı Çevrim Senkronizasyon</span></div>
      <div class="page-sub">Antrenman harcaması, yorgunluk (RPE) ve beslenme bütçesinin anlık (&lt;300 ms) dinamik dengesi</div>
    </div>
    <div class="top-badges">
      <span class="badge b-violet">⚡ Canlı Senkron: 38 ms</span>
      <span class="badge b-pink">🔥 Push Day Aktif (+465 kcal)</span>
      <span class="badge b-cyan">💧 Kreatin +500 ml Aktif</span>
    </div>
  </div>

  <!-- Top 4 KPI Row -->
  <div class="grid" style="grid-template-columns: 1.45fr 1fr 1fr 1.15fr;">
    <div class="card violet-highlight" style="display:flex; align-items:center; gap:18px;">
      <svg width="144" height="144" viewBox="0 0 160 160" style="flex-shrink:0;">
        <defs>
          <linearGradient id="ringV" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#8B5CF6"/>
            <stop offset="55%" stop-color="#C026D3"/>
            <stop offset="100%" stop-color="#EC4899"/>
          </linearGradient>
        </defs>
        <circle cx="80" cy="80" r="64" stroke="rgba(255,255,255,0.08)" stroke-width="13" fill="none"/>
        <circle cx="80" cy="80" r="64" stroke="url(#ringV)" stroke-width="13" fill="none"
                stroke-dasharray="402" stroke-dashoffset="124" stroke-linecap="round" transform="rotate(-90 80 80)"/>
        <text x="80" y="75" text-anchor="middle" fill="#FFF" font-size="25" font-weight="800" font-family="Plus Jakarta Sans">905</text>
        <text x="80" y="95" text-anchor="middle" fill="#C4B5FD" font-size="10.5" font-weight="700" font-family="Plus Jakarta Sans">KALAN KCAL</text>
      </svg>
      <div style="display:flex; flex-direction:column; gap:8px; flex:1;">
        <span class="badge b-violet" style="width:fit-content;">Kapalı Çevrim Bütçe</span>
        <div style="font-size:12px; color:#CBD5E1; display:flex; justify-content:space-between;"><span>Temel Hedef:</span><b>2.380 kcal</b></div>
        <div style="font-size:12px; color:#F9A8D4; display:flex; justify-content:space-between;"><span>Antrenman Eforu:</span><b>+465 kcal</b></div>
        <div style="font-size:12px; color:#34D399; display:flex; justify-content:space-between; border-top:1px solid rgba(255,255,255,0.08); padding-top:6px;"><span>Toplam Kota:</span><b>2.845 kcal</b></div>
        <div style="font-size:12px; color:#94A3B8; display:flex; justify-content:space-between;"><span>Tüketilen:</span><b style="color:#FFF;">1.940 kcal</b></div>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-title" style="margin-bottom:4px;">🔥 Spor Eforu <span class="badge b-pink">RPE 8/10</span></div>
      <div>
        <div style="font-size:32px; font-weight:800; color:#F472B6;">+465 <span style="font-size:13px; color:#94A3B8;">kcal</span></div>
        <div style="font-size:11.5px; color:#94A3B8; margin-top:4px;">55 dk Göğüs/Omuz/Triceps • 6.0 MET</div>
      </div>
      <div style="background:rgba(236,72,153,0.12); border:1px solid rgba(236,72,153,0.3); border-radius:10px; padding:8px 10px; font-size:11px; color:#F9A8D4;">
        ⚡ Protein hedefi kas toparlanması için <b>+16 g</b> artırıldı (135 g)
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-title" style="margin-bottom:4px;">💧 Hidrasyon <span class="badge b-cyan">%79</span></div>
      <div>
        <div style="font-size:30px; font-weight:800; color:#67E8F9;">2.750 <span style="font-size:13px; color:#94A3B8;">/ 3.500 ml</span></div>
        <div class="bar-bg" style="margin-top:8px;"><div class="bar-fill" style="width:79%; background:linear-gradient(90deg, #06B6D4, #8B5CF6);"></div></div>
      </div>
      <div style="background:rgba(6,182,212,0.12); border:1px solid rgba(6,182,212,0.28); border-radius:10px; padding:8px 10px; font-size:11px; color:#67E8F9;">
        💊 Kreatin 5g kaydı → <b>+500 ml</b> eklendi
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; justify-content:space-between;">
      <div class="card-title" style="margin-bottom:6px;">🥩 Canlı Makrolar</div>
      <div style="display:flex; flex-direction:column; gap:10px;">
        <div>
          <div style="display:flex; justify-content:space-between; font-size:11.5px; margin-bottom:4px;"><span>Protein</span><b style="color:#C4B5FD;">114 / 135 g</b></div>
          <div class="bar-bg"><div class="bar-fill" style="width:84%; background:linear-gradient(90deg,#7C3AED,#C026D3);"></div></div>
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; font-size:11.5px; margin-bottom:4px;"><span>Karbonhidrat</span><b style="color:#FCD34D;">228 / 345 g</b></div>
          <div class="bar-bg"><div class="bar-fill" style="width:66%; background:#F59E0B;"></div></div>
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; font-size:11.5px; margin-bottom:4px;"><span>Sağlıklı Yağ</span><b style="color:#34D399;">58 / 76 g</b></div>
          <div class="bar-bg"><div class="bar-fill" style="width:76%; background:#10B981;"></div></div>
        </div>
      </div>
    </div>
  </div>

  <!-- Bottom Split: NLP Meal Entry + Today's Logs -->
  <div class="grid" style="grid-template-columns: 1.3fr 1fr; flex: 1;">
    <div class="card" style="display:flex; flex-direction:column; gap:14px;">
      <div class="card-title">🎙️ Doğal Dil ile Hızlı Öğün Kaydı (Spring AI NER Katmanı) <span class="badge b-violet">Macro-F1: 0.89 • MAE: 31 kcal</span></div>
      <div style="display:flex; gap:10px;">
        <div style="flex:1; background:#0B0C16; border:1.5px solid rgba(168,85,247,0.5); border-radius:12px; padding:12px 14px; font-size:13px; color:#FFF;">
          "Akşam 180g ızgara tavuk göğsü, 1 tabak bulgur pilavı ve 1 ölçek whey protein içtim"
        </div>
        <div class="btn-primary">⚡ Çözümle & Kaydet</div>
      </div>

      <div style="background:rgba(124,58,237,0.1); border:1px solid rgba(139,92,246,0.28); border-radius:14px; padding:14px;">
        <div style="font-size:11px; font-weight:700; color:#C4B5FD; margin-bottom:10px; display:flex; justify-content:space-between;">
          <span>NLP VARLIK AYRIŞTIRMA SONUCU (OTOMATİK DOĞRULANDI)</span>
          <span class="mono" style="color:#34D399;">POST /api/v1/meals/nlp → 201 Created</span>
        </div>
        <div class="grid g-3" style="gap:10px;">
          <div style="background:rgba(9,10,18,0.75); border:1px solid rgba(255,255,255,0.08); border-radius:11px; padding:10px;">
            <div style="font-size:12px; font-weight:700;">🍗 Izgara Tavuk Göğsü</div>
            <div style="font-size:10.5px; color:#94A3B8; margin-top:2px;">Miktar: 180 g</div>
            <div style="font-size:11.5px; color:#C4B5FD; font-weight:700; margin-top:5px;">297 kcal • 55.8g P</div>
          </div>
          <div style="background:rgba(9,10,18,0.75); border:1px solid rgba(255,255,255,0.08); border-radius:11px; padding:10px;">
            <div style="font-size:12px; font-weight:700;">🌾 Bulgur Pilavı</div>
            <div style="font-size:10.5px; color:#94A3B8; margin-top:2px;">Miktar: 1 tabak (200 g)</div>
            <div style="font-size:11.5px; color:#FCD34D; font-weight:700; margin-top:5px;">240 kcal • 7.2g P</div>
          </div>
          <div style="background:rgba(9,10,18,0.75); border:1px solid rgba(168,85,247,0.35); border-radius:11px; padding:10px;">
            <div style="font-size:12px; font-weight:700;">🥤 Whey Protein İzole</div>
            <div style="font-size:10.5px; color:#A78BFA; margin-top:2px;">Supplement • 1 ölçek</div>
            <div style="font-size:11.5px; color:#34D399; font-weight:700; margin-top:5px;">118 kcal • 25.0g P</div>
          </div>
        </div>
      </div>

      <div style="margin-top:auto; display:flex; align-items:center; justify-content:space-between; background:rgba(16,185,129,0.09); border:1px solid rgba(16,185,129,0.28); border-radius:12px; padding:11px 14px;">
        <div style="font-size:12px; color:#A7F3D0;"><b>Akşam İçin Akıllı Kiler Önerisi:</b> Kalan 905 kcal &amp; 21g protein hedefine uygun <b>3 sıfır israf tarif</b> hazır.</div>
        <div class="btn-ghost">Tarifleri Gör →</div>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column;">
      <div class="card-title">📋 Bugünün Kayıt Akışı (SQLite) <span class="badge b-emerald">Senkronize</span></div>
      <table>
        <thead><tr><th>Saat</th><th>Kayıt / Aktivite</th><th>Etki</th></tr></thead>
        <tbody>
          <tr><td class="mono muted">08:30</td><td><b>Yulaf + 3 Yumurta + Muz</b><br><span style="font-size:10.5px; color:#64748B;">NLP Öğün Kaydı</span></td><td><span class="badge b-violet">540 kcal • 32g P</span></td></tr>
          <tr><td class="mono muted">13:15</td><td><b>Zeytinyağlı Mercimek + Pilav</b><br><span style="font-size:10.5px; color:#64748B;">RAG Kiler Tarifi</span></td><td><span class="badge b-violet">620 kcal • 24g P</span></td></tr>
          <tr><td class="mono muted">17:45</td><td><b>Push Day (Göğüs/Omuz)</b><br><span style="font-size:10.5px; color:#F472B6;">Yeni 1RM Rekoru! (67.5 kg)</span></td><td><span class="badge b-pink">+465 kcal Kota</span></td></tr>
          <tr><td class="mono muted">18:50</td><td><b>Kreatin 5g + Whey 1 Ölçek</b><br><span style="font-size:10.5px; color:#67E8F9;">Su hedefi +500 ml arttı</span></td><td><span class="badge b-cyan">+25g P • +500ml</span></td></tr>
          <tr><td class="mono muted">20:10</td><td><b>Izgara Tavuk + Bulgur</b><br><span style="font-size:10.5px; color:#64748B;">NLP Öğün Kaydı</span></td><td><span class="badge b-violet">655 kcal • 63g P</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 3: GYMFIT STUDIO — SPLIT, BRZYCKI 1RM & SMART EXERCISE SUBSTITUTION
# ==============================================================================
screen_3 = wrap_page("gymfit/studio", "gym", """
  <div class="topbar">
    <div>
      <div class="page-title">GymFit Studio: <span>Progresif Aşırı Yükleme & 1RM</span></div>
      <div class="page-sub">Brzycki 1RM güç analitiği, haftalık kas hacmi ve ekipman dolu olduğunda tek tıkla Akıllı Egzersiz İkamesi</div>
    </div>
    <div class="top-badges">
      <span class="badge b-violet">4 Gün Upper/Lower Split</span>
      <span class="badge b-pink">876 Egzersiz • MET Eşli</span>
      <div class="btn-primary" style="padding:8px 14px;">🔥 Antrenmanı Bitir (+465 kcal)</div>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.45fr 1fr; flex: 1;">
    <!-- Left: Workout Logger + 1RM Chart -->
    <div style="display:flex; flex-direction:column; gap:16px;">
      <div class="card">
        <div class="card-title">🏋️ Bugünkü Program: Üst Vücut A (Hipertrofi) <span class="badge b-emerald">Haftalık Hacim: 14.820 kg (+6.4%)</span></div>
        <table>
          <thead><tr><th>Egzersiz</th><th>Set × Tekrar</th><th>Ağırlık</th><th>Brzycki 1RM</th><th>İşlem</th></tr></thead>
          <tbody>
            <tr style="background:rgba(124,58,237,0.1);">
              <td><b>Barbell Bench Press</b><br><span style="font-size:10.5px; color:#A78BFA;">Göğüs • Compound • Barbell</span></td>
              <td class="mono">4 × 8</td>
              <td class="mono"><b>55 kg</b></td>
              <td><span class="badge b-violet mono">68.3 kg ▲</span></td>
              <td><span class="badge b-amber" style="cursor:pointer;">⇄ Alet Dolu (İkame)</span></td>
            </tr>
            <tr>
              <td><b>Incline Dumbbell Press</b><br><span style="font-size:10.5px; color:#94A3B8;">Üst Göğüs • Compound • Dumbbell</span></td>
              <td class="mono">3 × 10</td>
              <td class="mono"><b>20 kg ×2</b></td>
              <td><span class="badge b-emerald mono">53.3 kg ▲</span></td>
              <td><span class="badge b-emerald">✓ Tamamlandı</span></td>
            </tr>
            <tr>
              <td><b>Lat Pulldown (Geniş Tutuş)</b><br><span style="font-size:10.5px; color:#94A3B8;">Sırt • Compound • Cable</span></td>
              <td class="mono">4 × 10</td>
              <td class="mono"><b>45 kg</b></td>
              <td><span class="badge b-emerald mono">60.0 kg</span></td>
              <td><span class="badge b-emerald">✓ Tamamlandı</span></td>
            </tr>
            <tr>
              <td><b>Overhead Dumbbell Press</b><br><span style="font-size:10.5px; color:#94A3B8;">Omuz • Compound • Dumbbell</span></td>
              <td class="mono">3 × 10</td>
              <td class="mono"><b>14 kg ×2</b></td>
              <td><span class="badge b-violet mono">37.3 kg</span></td>
              <td><span class="badge b-cyan">Devam Ediyor</span></td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Brzycki 1RM Chart Card -->
      <div class="card" style="flex:1; display:flex; flex-direction:column;">
        <div class="card-title">📈 Brzycki 1RM Kuvvet Gelişim Eğrisi (Barbell Bench Press) <span class="badge b-pink">Progresif Artış: +2.5 kg Önerisi</span></div>
        <div style="display:flex; align-items:center; gap:20px; flex:1;">
          <svg width="520" height="175" viewBox="0 0 520 175" style="flex:1;">
            <defs>
              <linearGradient id="areaGrad" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.45"/>
                <stop offset="100%" stop-color="#8B5CF6" stop-opacity="0.0"/>
              </linearGradient>
            </defs>
            <g stroke="rgba(255,255,255,0.06)" stroke-width="1">
              <line x1="40" y1="25" x2="500" y2="25"/>
              <line x1="40" y1="65" x2="500" y2="65"/>
              <line x1="40" y1="105" x2="500" y2="105"/>
              <line x1="40" y1="145" x2="500" y2="145"/>
            </g>
            <g fill="#64748B" font-size="10" font-family="JetBrains Mono">
              <text x="6" y="28">70kg</text><text x="6" y="68">65kg</text><text x="6" y="108">60kg</text><text x="6" y="148">55kg</text>
              <text x="50" y="164">Hft 1</text><text x="135" y="164">Hft 2</text><text x="220" y="164">Hft 3</text>
              <text x="305" y="164">Hft 4</text><text x="390" y="164">Hft 5</text><text x="468" y="164">Hft 6</text>
            </g>
            <path d="M 60,132 L 145,118 L 230,104 L 315,82 L 400,64 L 480,38 L 480,145 L 60,145 Z" fill="url(#areaGrad)"/>
            <polyline fill="none" stroke="#A855F7" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"
                      points="60,132 145,118 230,104 315,82 400,64 480,38"/>
            <g fill="#EC4899" stroke="#FFF" stroke-width="2">
              <circle cx="60" cy="132" r="5"/><circle cx="145" cy="118" r="5"/><circle cx="230" cy="104" r="5"/>
              <circle cx="315" cy="82" r="5"/><circle cx="400" cy="64" r="5"/><circle cx="480" cy="38" r="6.5"/>
            </g>
            <rect x="405" y="10" width="94" height="22" rx="6" fill="#7C3AED"/>
            <text x="452" y="25" text-anchor="middle" fill="#FFF" font-size="10.5" font-weight="700" font-family="JetBrains Mono">68.3 kg 1RM</text>
          </svg>
          <div style="width:175px; background:rgba(124,58,237,0.12); border:1px solid rgba(168,85,247,0.3); border-radius:14px; padding:12px;">
            <div style="font-size:10px; color:#C4B5FD; font-weight:700;">BRZYCKI FORMÜLÜ</div>
            <div class="mono" style="font-size:11px; color:#FFF; margin:6px 0; background:rgba(0,0,0,0.35); padding:6px 8px; border-radius:7px;">1RM = W / (1.0278 - 0.0278·R)</div>
            <div style="font-size:11px; color:#94A3B8; line-height:1.45;">Son 2 haftada <b>RPE ≤ 8</b> ile hedef tekrar tamamlandı → Gelecek hafta <b>57.5 kg</b> öneriliyor.</div>
          </div>
        </div>
      </div>
    </div>

    <!-- Right: Smart Exercise Substitution Panel -->
    <div class="card violet-highlight" style="display:flex; flex-direction:column; gap:14px;">
      <div class="card-title">⇄ Akıllı Egzersiz İkame Motoru <span class="badge b-amber">Alet Dolu Modu</span></div>
      <div style="background:rgba(9,10,18,0.65); border:1px solid rgba(245,158,11,0.35); border-radius:12px; padding:12px;">
        <div style="font-size:10.5px; color:#FCD34D; font-weight:700;">DEĞİŞTİRİLECEK HAREKET</div>
        <div style="font-size:15px; font-weight:800; color:#FFF; margin-top:3px;">Barbell Bench Press</div>
        <div style="font-size:11px; color:#94A3B8; margin-top:2px;">Ana Kas: <b style="color:#DDD6FE;">chest</b> • Yardımcı: triceps, shoulders • Mekanik: compound</div>
      </div>

      <div style="font-size:11.5px; font-weight:700; color:#C4B5FD;">Biyomekanik Eşdeğer Alternatifler (Ekipman: Dambıl / Kablo / Makine)</div>

      <div style="background:rgba(16,185,129,0.1); border:1.5px solid rgba(16,185,129,0.45); border-radius:14px; padding:13px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <b style="font-size:14px; color:#FFF;">1. Flat Dumbbell Bench Press</b>
          <span class="badge b-emerald">%96 Kas Uyumu</span>
        </div>
        <div style="font-size:11px; color:#A7F3D0; margin:5px 0 9px;">Ekipman: <b>Dumbbell</b> • Force: Push • Önerilen Yük: <b>22.5 kg × 2</b></div>
        <div class="btn-primary" style="padding:6px 12px; font-size:11.5px;">✓ Bu Hareketle Değiştir</div>
      </div>

      <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(168,85,247,0.22); border-radius:14px; padding:13px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <b style="font-size:13.5px; color:#FFF;">2. Machine Chest Press</b>
          <span class="badge b-violet">%92 Kas Uyumu</span>
        </div>
        <div style="font-size:11px; color:#94A3B8; margin:5px 0 8px;">Ekipman: <b>Machine</b> • Düşük eklem yükü • Önerilen: <b>50 kg</b></div>
        <div class="btn-ghost" style="padding:5px 11px; font-size:11px;">Seç</div>
      </div>

      <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(168,85,247,0.22); border-radius:14px; padding:13px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <b style="font-size:13.5px; color:#FFF;">3. Weighted Push-Up (Ev/Ekipmansız)</b>
          <span class="badge b-cyan">%87 Kas Uyumu</span>
        </div>
        <div style="font-size:11px; color:#94A3B8; margin:5px 0 8px;">Ekipman: <b>Body Only</b> • Evde sıfır ekipman ikamesi</div>
        <div class="btn-ghost" style="padding:5px 11px; font-size:11px;">Seç</div>
      </div>

      <div style="margin-top:auto; background:rgba(9,10,18,0.6); border-radius:11px; padding:10px 12px; font-size:11px; color:#94A3B8; display:flex; justify-content:space-between; align-items:center;">
        <span>Algılanan Yorgunluk (RPE): <b style="color:#F9A8D4;">8 / 10</b></span>
        <span class="mono" style="color:#C4B5FD;">POST /api/v1/workouts/sync</span>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 4: SMART PANTRY & RAG RECIPE RECOMMENDER (CHROMADB + ALLERGEN SHIELD)
# ==============================================================================
screen_4 = wrap_page("pantry/rag-recipes", "pantry", """
  <div class="topbar">
    <div>
      <div class="page-title">Akıllı Mutfak & <span>ChromaDB RAG Tarif Motoru</span></div>
      <div class="page-sub">3.320 temizlenmiş Türk tarifi üzerinde all-MiniLM-L6-v2 vektör araması ve %0 alerjen ihlali kalkanı</div>
    </div>
    <div class="top-badges">
      <span class="badge b-emerald">🛡️ Laktozsuz & Fıstıksız Filtre Aktif</span>
      <span class="badge b-violet">ChromaDB Cosine • P@5: 0.86</span>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 0.85fr 1.65fr; flex: 1;">
    <!-- Left Pantry Inventory -->
    <div class="card" style="display:flex; flex-direction:column; gap:14px;">
      <div class="card-title">🧊 Kiler Envanterim <span class="badge b-violet">9 Malzeme</span></div>
      <div style="background:#0B0C16; border:1px solid rgba(168,85,247,0.3); border-radius:11px; padding:9px 12px; font-size:12px; color:#94A3B8;">
        🔍 Malzeme ekle (örn: kırmızı mercimek)...
      </div>
      <div style="display:flex; flex-wrap:wrap; gap:7px;">
        <span class="badge b-violet" style="padding:6px 11px;">✓ Tavuk Göğsü (500g)</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Kuru Soğan</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Yeşil Biber</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Domates</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Pirinç</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Zeytinyağı</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Sarımsak</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Salça</span>
        <span class="badge b-violet" style="padding:6px 11px;">✓ Yumurta (6 ad.)</span>
      </div>

      <div style="border-top:1px solid rgba(255,255,255,0.07); padding-top:12px;">
        <div style="font-size:11.5px; font-weight:700; color:#CBD5E1; margin-bottom:8px;">Arama Kısıtları</div>
        <div style="display:flex; flex-direction:column; gap:8px; font-size:12px;">
          <div style="display:flex; justify-content:space-between; background:rgba(255,255,255,0.03); padding:8px 11px; border-radius:9px;">
            <span class="muted">Kategori</span><b>Ana Yemek</b>
          </div>
          <div style="display:flex; justify-content:space-between; background:rgba(255,255,255,0.03); padding:8px 11px; border-radius:9px;">
            <span class="muted">Kalan Kalori Hedefi</span><b style="color:#C4B5FD;">≤ 905 kcal</b>
          </div>
          <div style="display:flex; justify-content:space-between; background:rgba(255,255,255,0.03); padding:8px 11px; border-radius:9px;">
            <span class="muted">Maks. Pişirme Süresi</span><b>35 dk</b>
          </div>
        </div>
      </div>

      <div style="margin-top:auto;">
        <div class="btn-primary" style="width:100%; justify-content:center; padding:12px;">🧠 RAG Vektör Araması Başlat</div>
        <div style="text-align:center; font-size:10.5px; color:#64748B; margin-top:7px;" class="mono">GET /api/v1/recipes/recommend?mode=rag</div>
      </div>
    </div>

    <!-- Right RAG Recommendations -->
    <div style="display:flex; flex-direction:column; gap:13px;">
      <div class="card violet-highlight" style="padding:16px 18px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
          <div style="display:flex; align-items:center; gap:10px;">
            <b style="font-size:17px; color:#FFF;">Tavuklu Sebzeli Sote & Pirinç Pilavı</b>
            <span class="badge b-emerald">🛡️ Alerjen Güvenli</span>
          </div>
          <span class="badge b-violet" style="font-size:12px;">%94 Semantik Eşleşme</span>
        </div>
        <div style="font-size:11.5px; color:#94A3B8; margin-bottom:10px;">
          ID: <span class="mono">TR-0418</span> • Kategori: <b>Ana Yemek</b> • Hazırlık: <b>15 dk</b> • Pişirme: <b>25 dk</b> • <b>540 kcal | 44g Protein</b>
        </div>
        <div style="display:flex; gap:14px; font-size:12px; margin-bottom:11px;">
          <div style="flex:1; background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.28); border-radius:10px; padding:8px 11px;">
            <span style="color:#6EE7B7; font-weight:700;">Evde Var (7/8):</span> tavuk göğsü, soğan, yeşil biber, domates, sarımsak, zeytinyağı, salça
          </div>
          <div style="width:210px; background:rgba(244,63,94,0.1); border:1px solid rgba(244,63,94,0.28); border-radius:10px; padding:8px 11px;">
            <span style="color:#FDA4AF; font-weight:700;">Eksik (1):</span> kekik / defne yaprağı
          </div>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="font-size:11px; color:#C4B5FD;">✨ Sıfır israf skoru: %88 kiler kullanımı</span>
          <div style="display:flex; gap:8px;">
            <div class="btn-ghost">Tarif Adımları</div>
            <div class="btn-primary" style="padding:7px 14px; font-size:11.5px;">🛒 Eksiği ILP Sepetine Aktar</div>
          </div>
        </div>
      </div>

      <div class="card" style="padding:16px 18px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
          <div style="display:flex; align-items:center; gap:10px;">
            <b style="font-size:16px; color:#FFF;">Fırında Sebzeli Tavuk Güveç</b>
            <span class="badge b-emerald">🛡️ Alerjen Güvenli</span>
          </div>
          <span class="badge b-violet">%89 Semantik Eşleşme</span>
        </div>
        <div style="font-size:11.5px; color:#94A3B8; margin-bottom:10px;">
          ID: <span class="mono">TR-1102</span> • Kategori: <b>Ana Yemek</b> • Hazırlık: <b>20 dk</b> • Pişirme: <b>30 dk</b> • <b>485 kcal | 41g Protein</b>
        </div>
        <div style="display:flex; gap:14px; font-size:12px; margin-bottom:10px;">
          <div style="flex:1; background:rgba(16,185,129,0.08); border-radius:10px; padding:8px 11px;">
            <span style="color:#34D399; font-weight:700;">Evde Var (6/8):</span> tavuk, soğan, domates, biber, sarımsak, zeytinyağı
          </div>
          <div style="width:210px; background:rgba(244,63,94,0.08); border-radius:10px; padding:8px 11px;">
            <span style="color:#FDA4AF; font-weight:700;">Eksik (2):</span> patates, mantar
          </div>
        </div>
        <div style="display:flex; justify-content:flex-end; gap:8px;">
          <div class="btn-ghost">Tarif Adımları</div>
          <div class="btn-ghost" style="border-color:#A855F7; color:#FFF;">🛒 Eksikleri Sepete Ekle</div>
        </div>
      </div>

      <div class="card" style="padding:15px 18px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
          <div style="display:flex; align-items:center; gap:10px;">
            <b style="font-size:16px; color:#FFF;">Domatesli Biberli Protein Menemen</b>
            <span class="badge b-emerald">🛡️ Alerjen Güvenli</span>
          </div>
          <span class="badge b-cyan">%86 Semantik Eşleşme</span>
        </div>
        <div style="font-size:11.5px; color:#94A3B8; margin-bottom:8px;">
          ID: <span class="mono">TR-2204</span> • Kategori: <b>Kahvaltı</b> • Hazırlık: <b>10 dk</b> • Pişirme: <b>12 dk</b> • <b>390 kcal | 26g Protein</b>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="font-size:12px; color:#34D399; font-weight:700;">✓ Eksik malzeme yok — Hemen pişirmeye hazır!</span>
          <div class="btn-ghost">Öğün Olarak İşle →</div>
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 5: ILP BUDGET-CONSTRAINED SMART SHOPPING CART (GOOGLE OR-TOOLS)
# ==============================================================================
screen_5 = wrap_page("shopping/ilp-optimizer", "cart", """
  <div class="topbar">
    <div>
      <div class="page-title">Bütçe Kısıtlı <span>ILP Akıllı Alışveriş Sepeti</span></div>
      <div class="page-sub">Haftalık menüden kiler envanteri düşüldükten sonra Google OR-Tools (CBC) ile protein/maliyet optimizasyonu</div>
    </div>
    <div class="top-badges">
      <span class="badge b-emerald">✓ %100 Bütçe Uyumu</span>
      <span class="badge b-violet">OR-Tools ILP • Çözüm: 64 ms</span>
    </div>
  </div>

  <div class="grid" style="grid-template-columns: 1.45fr 1fr; flex: 1;">
    <div class="card" style="display:flex; flex-direction:column;">
      <div class="card-title">📋 Kiler Düşümlü Haftalık Optimize Tedarik Listesi <span class="badge b-cyan">6 Eksik Ürün (4 Ürün Kilerden Düşüldü)</span></div>
      <table>
        <thead><tr><th>Durum</th><th>Ürün & Optimize Paket</th><th>Reyon</th><th>Protein</th><th>Birim Fiyat</th></tr></thead>
        <tbody>
          <tr>
            <td><span style="color:#A855F7; font-size:16px;">☐</span></td>
            <td><b>Tavuk Göğsü (Fileto)</b><br><span style="font-size:10.5px; color:#34D399;">En yüksek Protein/₺ seçimi</span></td>
            <td><span class="badge b-pink">Kasap</span></td>
            <td class="mono"><b>230 g</b></td>
            <td class="mono"><b>185 ₺</b></td>
          </tr>
          <tr>
            <td><span style="color:#A855F7; font-size:16px;">☐</span></td>
            <td><b>Kırmızı Mercimek (1 kg)</b><br><span style="font-size:10.5px; color:#94A3B8;">Bitkisel protein & lif desteği</span></td>
            <td><span class="badge b-violet">Bakliyat</span></td>
            <td class="mono"><b>240 g</b></td>
            <td class="mono"><b>58 ₺</b></td>
          </tr>
          <tr>
            <td><span style="color:#A855F7; font-size:16px;">☐</span></td>
            <td><b>Yulaf Ezmesi (1 kg)</b><br><span style="font-size:10.5px; color:#94A3B8;">Haftalık kahvaltı karbonhidratı</span></td>
            <td><span class="badge b-violet">Kuru Gıda</span></td>
            <td class="mono"><b>130 g</b></td>
            <td class="mono"><b>64 ₺</b></td>
          </tr>
          <tr>
            <td><span style="color:#A855F7; font-size:16px;">☐</span></td>
            <td><b>Köy Yumurtası (15'li)</b><br><span style="font-size:10.5px; color:#94A3B8;">Kilerdeki 6 adet düşüldü</span></td>
            <td><span class="badge b-cyan">Kahvaltılık</span></td>
            <td class="mono"><b>95 g</b></td>
            <td class="mono"><b>75 ₺</b></td>
          </tr>
          <tr>
            <td><span style="color:#10B981; font-size:16px;">☑</span></td>
            <td><span style="text-decoration:line-through; color:#64748B;"><b>Ispanak & Mantar (750 g)</b></span></td>
            <td><span class="badge b-emerald">Manav</span></td>
            <td class="mono muted">22 g</td>
            <td class="mono muted">68 ₺</td>
          </tr>
          <tr>
            <td><span style="color:#10B981; font-size:16px;">☑</span></td>
            <td><span style="text-decoration:line-through; color:#64748B;"><b>Patates & Mevsim Yeşilliği</b></span></td>
            <td><span class="badge b-emerald">Manav</span></td>
            <td class="mono muted">14 g</td>
            <td class="mono muted">42 ₺</td>
          </tr>
        </tbody>
      </table>

      <div style="margin-top:auto; background:rgba(124,58,237,0.1); border:1px solid rgba(168,85,247,0.28); border-radius:12px; padding:11px 14px; display:flex; justify-content:space-between; align-items:center;">
        <div style="font-size:11.5px; color:#DDD6FE;">
          ♻️ <b>Kiler Tasarrufu:</b> Zeytinyağı, pirinç, salça ve soğan evde mevcut olduğu için çift alım engellendi (<b>-148 ₺</b>).
        </div>
        <div class="btn-primary" style="padding:7px 14px; font-size:11.5px;">↻ Sepeti Yeniden Optimize Et</div>
      </div>
    </div>

    <div style="display:flex; flex-direction:column; gap:16px;">
      <div class="card violet-highlight">
        <div class="card-title">💰 Bütçe Tavanı & Tasarruf Analitiği <span class="badge b-emerald">%23.1 Tasarruf</span></div>
        <div style="margin-bottom:14px;">
          <div style="display:flex; justify-content:space-between; font-size:12px; margin-bottom:6px;">
            <span class="muted">Haftalık Bütçe Tavanı (B_max):</span>
            <b style="color:#C4B5FD; font-size:15px;" class="mono">550 ₺</b>
          </div>
          <div class="bar-bg" style="height:10px;">
            <div class="bar-fill" style="width:89%; background:linear-gradient(90deg, #7C3AED, #EC4899);"></div>
          </div>
          <div style="display:flex; justify-content:space-between; font-size:10.5px; color:#94A3B8; margin-top:4px;">
            <span>Optimize Tutar: 492 ₺</span><span>Kalan Pay: +58 ₺</span>
          </div>
        </div>

        <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-bottom:12px;">
          <div style="background:rgba(9,10,18,0.65); border-radius:12px; padding:12px; border:1px solid rgba(255,255,255,0.08);">
            <div style="font-size:10.5px; color:#94A3B8;">Sezgisel (Standart) Sepet</div>
            <div style="font-size:22px; font-weight:800; color:#94A3B8; text-decoration:line-through; margin-top:3px;">640 ₺</div>
          </div>
          <div style="background:rgba(16,185,129,0.14); border-radius:12px; padding:12px; border:1px solid rgba(16,185,129,0.4);">
            <div style="font-size:10.5px; color:#6EE7B7;">ILP Optimize Sepet</div>
            <div style="font-size:24px; font-weight:800; color:#34D399; margin-top:3px;">492 ₺</div>
          </div>
        </div>

        <div style="background:rgba(9,10,18,0.65); border-radius:11px; padding:10px 12px; font-size:11.5px; display:flex; flex-direction:column; gap:5px;">
          <div style="display:flex; justify-content:space-between;"><span class="muted">Sağlanan Haftalık Protein:</span><b style="color:#C4B5FD;">731 g (%100 Hedef)</b></div>
          <div style="display:flex; justify-content:space-between;"><span class="muted">Protein Başına Maliyet:</span><b style="color:#34D399;">0.67 ₺ / g protein</b></div>
          <div style="display:flex; justify-content:space-between;"><span class="muted">Alerjen Kontrolü:</span><b style="color:#34D399;">Laktoz & Fıstık %0</b></div>
        </div>
      </div>

      <div class="card" style="flex:1; display:flex; flex-direction:column; gap:10px;">
        <div class="card-title">⚙️ Matematiksel Model & B Planı (Risk R3)</div>
        <div class="mono" style="font-size:11px; color:#DDD6FE; background:#0B0C16; border:1px solid rgba(168,85,247,0.22); padding:10px 12px; border-radius:10px; line-height:1.6;">
          min  Σ (c_i · x_i)<br>
          s.t. Σ (p_i · x_i) ≥ P_target - P_pantry<br>
          &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Σ (c_i · x_i) ≤ B_max (550 ₺)<br>
          &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;x_i ∈ Z≥0, allergen(i) = 0
        </div>
        <div style="background:rgba(245,158,11,0.1); border:1px solid rgba(245,158,11,0.3); border-radius:10px; padding:9px 11px; font-size:11px; color:#FDE68A;">
          🛡️ <b>Gevşetilmiş Kısıt (Relaxed Fallback):</b> Aşırı düşük bütçede ILP çözümsüz kalırsa sistem otomatik olarak protein alt sınırını %10 esneterek alternatif en ekonomik sepeti üretir.
        </div>
      </div>
    </div>
  </div>
""")


# ==============================================================================
# SCREEN 6: SMART SUPPLEMENT TRACKER & WEEKLY PERFORMANCE ANALYTICS
# ==============================================================================
screen_6 = wrap_page("supplements/analytics", "supp", """
  <div class="topbar">
    <div>
      <div class="page-title">Akıllı Supplement Takipçisi & <span>Haftalık Analitik</span></div>
      <div class="page-sub">Takviye alımlarının protein sayacına ve günlük su hedefine otomatik yansıtılması + 7 günlük ilerleme</div>
    </div>
    <div class="top-badges">
      <span class="badge b-cyan">💧 Kreatin → +500 ml Oto-Senkron</span>
      <span class="badge b-violet">Haftalık Uyum Skoru: %93</span>
    </div>
  </div>

  <!-- Supplement Cards -->
  <div class="grid g-3">
    <div class="card violet-highlight">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <span style="font-size:15px; font-weight:800;">🥤 Whey Protein İzole</span>
        <span class="badge b-emerald">✓ Alındı (18:50)</span>
      </div>
      <div style="font-size:12px; color:#CBD5E1; margin-bottom:12px;">Doz: <b>1 Ölçek (30 g)</b> • Laktozsuz İzole</div>
      <div style="background:rgba(124,58,237,0.22); border-radius:10px; padding:9px 11px; font-size:11.5px; color:#DDD6FE;">
        ⚡ Canlı protein sayacına <b>+25 g</b> otomatik eklendi.
      </div>
    </div>

    <div class="card" style="border-color:rgba(6,182,212,0.45); background:linear-gradient(145deg, rgba(6,182,212,0.14), rgba(18,20,34,0.92));">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <span style="font-size:15px; font-weight:800;">⚡ Kreatin Monohidrat</span>
        <span class="badge b-emerald">✓ Alındı (18:50)</span>
      </div>
      <div style="font-size:12px; color:#CBD5E1; margin-bottom:12px;">Doz: <b>5 g</b> • Günlük Seri: <b>18 Gün 🔥</b></div>
      <div style="background:rgba(6,182,212,0.18); border-radius:10px; padding:9px 11px; font-size:11.5px; color:#A5F3FC;">
        💧 Günlük su hedefi 3.000 ml → <b>3.500 ml (+500 ml)</b> güncellendi!
      </div>
    </div>

    <div class="card">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
        <span style="font-size:15px; font-weight:800;">☀️ Vitamin D3 + Omega-3</span>
        <span class="badge b-amber">⏳ Bekliyor</span>
      </div>
      <div style="font-size:12px; color:#94A3B8; margin-bottom:12px;">Doz: <b>2000 IU + 1000 mg</b> • Akşam yemeği ile</div>
      <div class="btn-primary" style="width:100%; justify-content:center; padding:8px;">+ Alındı Olarak İşaretle</div>
    </div>
  </div>

  <!-- Weekly Analytics Charts -->
  <div class="grid g-2" style="flex:1;">
    <div class="card" style="display:flex; flex-direction:column;">
      <div class="card-title">📊 7 Günlük Kalori Dengesi (Tüketilen vs. Dinamik Kota) <span class="badge b-violet">Ort. Sapma: 38 kcal</span></div>
      <svg width="100%" height="235" viewBox="0 0 540 235" style="margin-top:8px;">
        <g stroke="rgba(255,255,255,0.06)" stroke-width="1">
          <line x1="42" y1="25" x2="520" y2="25"/><line x1="42" y1="75" x2="520" y2="75"/>
          <line x1="42" y1="125" x2="520" y2="125"/><line x1="42" y1="175" x2="520" y2="175"/>
        </g>
        <g fill="#64748B" font-size="10" font-family="JetBrains Mono">
          <text x="2" y="29">3000</text><text x="2" y="79">2500</text><text x="2" y="129">2000</text><text x="2" y="179">1500</text>
        </g>
        <!-- Bars: Target (violet) & Consumed (pink/cyan) -->
        <g>
          <!-- Pzt -->
          <rect x="62" y="45" width="20" height="150" rx="5" fill="rgba(139,92,246,0.35)"/><rect x="85" y="50" width="20" height="145" rx="5" fill="#A855F7"/>
          <text x="83" y="214" text-anchor="middle" fill="#94A3B8" font-size="11">Pzt</text>
          <!-- Sal -->
          <rect x="128" y="84" width="20" height="111" rx="5" fill="rgba(139,92,246,0.35)"/><rect x="151" y="88" width="20" height="107" rx="5" fill="#A855F7"/>
          <text x="149" y="214" text-anchor="middle" fill="#94A3B8" font-size="11">Sal</text>
          <!-- Çar -->
          <rect x="194" y="38" width="20" height="157" rx="5" fill="rgba(139,92,246,0.35)"/><rect x="217" y="42" width="20" height="153" rx="5" fill="#C026D3"/>
          <text x="215" y="214" text-anchor="middle" fill="#94A3B8" font-size="11">Çar</text>
          <!-- Per -->
          <rect x="260" y="84" width="20" height="111" rx="5" fill="rgba(139,92,246,0.35)"/><rect x="283" y="80" width="20" height="115" rx="5" fill="#A855F7"/>
          <text x="281" y="214" text-anchor="middle" fill="#94A3B8" font-size="11">Per</text>
          <!-- Cum -->
          <rect x="326" y="42" width="20" height="153" rx="5" fill="rgba(139,92,246,0.35)"/><rect x="349" y="47" width="20" height="148" rx="5" fill="#EC4899"/>
          <text x="347" y="214" text-anchor="middle" fill="#94A3B8" font-size="11">Cum</text>
          <!-- Cmt -->
          <rect x="392" y="52" width="20" height="143" rx="5" fill="rgba(139,92,246,0.35)"/><rect x="415" y="56" width="20" height="139" rx="5" fill="#A855F7"/>
          <text x="413" y="214" text-anchor="middle" fill="#94A3B8" font-size="11">Cmt</text>
          <!-- Paz -->
          <rect x="458" y="40" width="20" height="155" rx="5" fill="rgba(139,92,246,0.35)"/><rect x="481" y="75" width="20" height="120" rx="5" fill="#10B981"/>
          <text x="479" y="214" text-anchor="middle" fill="#FFF" font-size="11" font-weight="700">Bugün</text>
        </g>
      </svg>
      <div style="display:flex; gap:16px; font-size:11px; color:#94A3B8; justify-content:center;">
        <span><b style="color:#8B5CF6;">■</b> Dinamik Kota (BMR + Spor)</span>
        <span><b style="color:#EC4899;">■</b> Tüketilen Kalori</span>
        <span><b style="color:#10B981;">■</b> Bugün (Devam)</span>
      </div>
    </div>

    <div class="card" style="display:flex; flex-direction:column; gap:12px;">
      <div class="card-title">🏆 Haftalık Özet Performans Karnesi <span class="badge b-emerald">Hedefle Uyumlu</span></div>
      <div class="grid g-2" style="gap:10px;">
        <div style="background:rgba(124,58,237,0.12); border:1px solid rgba(168,85,247,0.28); border-radius:12px; padding:13px;">
          <div style="font-size:11px; color:#C4B5FD;">Toplam Antrenman Hacmi</div>
          <div style="font-size:24px; font-weight:800; margin-top:4px;">14.820 <span style="font-size:12px; color:#A78BFA;">kg</span></div>
          <div style="font-size:11px; color:#34D399; margin-top:2px;">▲ Geçen haftaya göre +%6.4</div>
        </div>
        <div style="background:rgba(16,185,129,0.1); border:1px solid rgba(16,185,129,0.28); border-radius:12px; padding:13px;">
          <div style="font-size:11px; color:#6EE7B7;">Haftalık Mutfak Tasarrufu</div>
          <div style="font-size:24px; font-weight:800; color:#34D399; margin-top:4px;">148 <span style="font-size:12px;">₺</span></div>
          <div style="font-size:11px; color:#A7F3D0; margin-top:2px;">ILP + Sıfır İsraf Kiler Motoru</div>
        </div>
        <div style="background:rgba(6,182,212,0.1); border:1px solid rgba(6,182,212,0.28); border-radius:12px; padding:13px;">
          <div style="font-size:11px; color:#67E8F9;">Ortalama Günlük Protein</div>
          <div style="font-size:24px; font-weight:800; color:#67E8F9; margin-top:4px;">126 <span style="font-size:12px;">g / gün</span></div>
          <div style="font-size:11px; color:#A5F3FC; margin-top:2px;">Whey dahil %98 hedef uyumu</div>
        </div>
        <div style="background:rgba(236,72,153,0.1); border:1px solid rgba(236,72,153,0.28); border-radius:12px; padding:13px;">
          <div style="font-size:11px; color:#F9A8D4;">Kreatin & Hidrasyon Serisi</div>
          <div style="font-size:24px; font-weight:800; color:#F472B6; margin-top:4px;">18 <span style="font-size:12px;">gün</span></div>
          <div style="font-size:11px; color:#FBCFE8; margin-top:2px;">Ort. 3.420 ml/gün su tüketimi</div>
        </div>
      </div>
      <div style="margin-top:auto; font-size:11.5px; color:#94A3B8; background:rgba(255,255,255,0.03); padding:10px 12px; border-radius:10px; display:flex; justify-content:space-between;">
        <span>Veri Dışa Aktarım (CSV / PDF Rapor)</span>
        <span class="mono" style="color:#C4B5FD;">GET /api/v1/analytics/weekly</span>
      </div>
    </div>
  </div>
""")


SCREENS = [
    ("ui_01_onboarding_profile", screen_1),
    ("ui_02_dashboard_cockpit", screen_2),
    ("ui_03_gymfit_1rm_substitute", screen_3),
    ("ui_04_pantry_rag_recipes", screen_4),
    ("ui_05_ilp_shopping_cart", screen_5),
    ("ui_06_supplements_analytics", screen_6),
]

for name, html in SCREENS:
    html_path = os.path.join(HTML_DIR, f"{name}.html")
    png_path = os.path.join(OUT_DIR, f"{name}.png")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        "--window-size=1440,900",
        f"--screenshot={png_path}",
        f"file:///{html_path.replace(os.sep, '/')}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"ERROR rendering {name}: {res.stderr}")
    else:
        print(f"OK rendered {png_path} ({os.path.getsize(png_path)//1024} KB)")
