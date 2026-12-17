"""
BLG403 - Profesyonel Teknik ve UML Diyagram Üreticisi (Bölüm 1: Diyagram 01 - 07)
Renk Sistemi: Kurumsal Kraliyet Moru (#4C1D95 / #7C3AED) + Gece Laciverti (#0F172A) + Açık Lavanta (#F5F3FF)
Beyaz zeminli, PDF raporda ve sunumda 2x Retina keskinliğinde okunabilir çıktılar.
"""

import os
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUT_DIR = os.path.abspath("design/diagrams")
HTML_DIR = os.path.abspath("design/diagrams_html")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)

COMMON_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
  background: #FFFFFF;
  color: #0F172A;
  padding: 26px 30px;
}
.diag-wrap {
  width: 100%; height: 100%;
  background: #FFFFFF;
  border: 1.5px solid #E2E8F0;
  border-radius: 16px;
  padding: 22px 26px;
  display: flex; flex-direction: column;
}
.diag-header {
  display: flex; align-items: center; justify-content: space-between;
  padding-bottom: 12px; margin-bottom: 16px;
  border-bottom: 2px solid #EDE9FE;
}
.diag-title { font-size: 19px; font-weight: 800; color: #3B0764; letter-spacing: -0.3px; }
.diag-sub { font-size: 11.5px; color: #64748B; margin-top: 2px; }
.diag-tag {
  background: #F5F3FF; color: #6D28D9; border: 1px solid #DDD6FE;
  padding: 5px 12px; border-radius: 999px; font-size: 11px; font-weight: 700;
}
.mono { font-family: 'JetBrains Mono', monospace; }
"""


def render_html(name, html_body, width=1320, height=780):
    full = f"""<!DOCTYPE html><html lang="tr"><head><meta charset="UTF-8">
<style>{COMMON_CSS} body {{ width:{width}px; height:{height}px; overflow:hidden; }}</style>
</head><body>{html_body}</body></html>"""
    hpath = os.path.join(HTML_DIR, f"{name}.html")
    ppath = os.path.join(OUT_DIR, f"{name}.png")
    with open(hpath, "w", encoding="utf-8") as f:
        f.write(full)
    cmd = [
        CHROME_PATH, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--force-device-scale-factor=2", f"--window-size={width},{height}",
        f"--screenshot={ppath}", f"file:///{hpath.replace(os.sep, '/')}"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"ERROR {name}: {res.stderr}")
    else:
        print(f"OK {name}.png ({os.path.getsize(ppath)//1024} KB)")


# ==============================================================================
# 01. GENEL SİSTEM MİMARİSİ DİYAGRAMI
# ==============================================================================
d01 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 1 — NEXUS FIT AI Genel Sistem Mimarisi</div>
      <div class="diag-sub">İstemci–Sunucu (Client–Server) ve Katmanlı Java Spring Boot 3.x + React 18 + SQLite + ChromaDB Mimarisi</div>
    </div>
    <div class="diag-tag">Sistem Tasarımı • Mimari Görünüm</div>
  </div>
  <svg width="100%" height="645" viewBox="0 0 1208 645">
    <defs>
      <marker id="arrV" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#7C3AED"/>
      </marker>
      <marker id="arrS" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#475569"/>
      </marker>
      <linearGradient id="gPurple" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="#4C1D95"/><stop offset="100%" stop-color="#7C3AED"/>
      </linearGradient>
      <linearGradient id="gDark" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="#0F172A"/><stop offset="100%" stop-color="#1E293B"/>
      </linearGradient>
    </defs>

    <!-- LAYER 1: CLIENT / FRONTEND -->
    <rect x="20" y="10" width="1168" height="118" rx="14" fill="#F5F3FF" stroke="#8B5CF6" stroke-width="2"/>
    <rect x="20" y="10" width="1168" height="32" rx="14" fill="url(#gPurple)"/>
    <rect x="20" y="28" width="1168" height="14" fill="url(#gPurple)"/>
    <text x="40" y="31" fill="#FFF" font-size="13" font-weight="800">SUNUM KATMANI (CLIENT) — React 18 + TypeScript + Vite + Tailwind CSS (Responsive Web SPA)</text>

    <g font-size="11.5" font-weight="700" text-anchor="middle">
      <rect x="42" y="54" width="175" height="58" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="129" y="79" fill="#3B0764">Biyometrik Kokpit</text>
      <text x="129" y="97" fill="#64748B" font-size="10" font-weight="500">Kalori/Protein Halkası &amp; NLP</text>

      <rect x="232" y="54" width="175" height="58" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="319" y="79" fill="#3B0764">GymFit Studio</text>
      <text x="319" y="97" fill="#64748B" font-size="10" font-weight="500">Split, Brzycki 1RM &amp; İkame</text>

      <rect x="422" y="54" width="175" height="58" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="509" y="79" fill="#3B0764">Akıllı Mutfak (RAG)</text>
      <text x="509" y="97" fill="#64748B" font-size="10" font-weight="500">Kiler &amp; Alerjen Güvenlik</text>

      <rect x="612" y="54" width="175" height="58" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="699" y="79" fill="#3B0764">ILP Pazar Sepeti</text>
      <text x="699" y="97" fill="#64748B" font-size="10" font-weight="500">Bütçe &amp; Tasarruf Analitiği</text>

      <rect x="802" y="54" width="175" height="58" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="889" y="79" fill="#3B0764">Supplement &amp; Analitik</text>
      <text x="889" y="97" fill="#64748B" font-size="10" font-weight="500">Whey, Kreatin (+500ml Su)</text>

      <rect x="992" y="54" width="175" height="58" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="1079" y="79" fill="#3B0764">Profil &amp; Alerjenler</text>
      <text x="1079" y="97" fill="#64748B" font-size="10" font-weight="500">Mifflin-St Jeor &amp; JWT Auth</text>
    </g>

    <!-- ARROW CLIENT -> BACKEND -->
    <line x1="604" y1="128" x2="604" y2="168" stroke="#7C3AED" stroke-width="2.5" marker-end="url(#arrV)"/>
    <rect x="444" y="136" width="320" height="22" rx="11" fill="#EDE9FE" stroke="#8B5CF6"/>
    <text x="604" y="151" text-anchor="middle" fill="#4C1D95" font-size="11" font-weight="700">HTTPS / REST JSON + Bearer JWT Token (Axios)</text>

    <!-- LAYER 2: JAVA SPRING BOOT BACKEND -->
    <rect x="20" y="172" width="1168" height="292" rx="14" fill="#F8FAFC" stroke="#334155" stroke-width="2"/>
    <rect x="20" y="172" width="1168" height="34" rx="14" fill="url(#gDark)"/>
    <rect x="20" y="190" width="1168" height="16" fill="url(#gDark)"/>
    <text x="40" y="194" fill="#FFF" font-size="13" font-weight="800">UYGULAMA KATMANI (BACK-END) — Java 21 + Spring Boot 3.x (Spring Web, Security, JPA, Spring AI, Actuator)</text>

    <!-- Security & API Gateway Strip -->
    <rect x="42" y="218" width="1124" height="44" rx="10" fill="#EEF2FF" stroke="#6366F1" stroke-width="1.5"/>
    <text x="64" y="244" fill="#312E81" font-size="12" font-weight="800">API &amp; Güvenlik Katmanı:</text>
    <rect x="242" y="226" width="210" height="28" rx="7" fill="#FFF" stroke="#A5B4FC"/>
    <text x="347" y="244" text-anchor="middle" fill="#3730A3" font-size="11" font-weight="700">Spring Security + JWT Filter</text>
    <rect x="466" y="226" width="210" height="28" rx="7" fill="#FFF" stroke="#A5B4FC"/>
    <text x="571" y="244" text-anchor="middle" fill="#3730A3" font-size="11" font-weight="700">REST Controllers (/api/v1/*)</text>
    <rect x="690" y="226" width="225" height="28" rx="7" fill="#FFF" stroke="#A5B4FC"/>
    <text x="802" y="244" text-anchor="middle" fill="#3730A3" font-size="11" font-weight="700">Bean Validation (@Valid) &amp; DTO</text>
    <rect x="929" y="226" width="220" height="28" rx="7" fill="#FFF" stroke="#A5B4FC"/>
    <text x="1039" y="244" text-anchor="middle" fill="#3730A3" font-size="11" font-weight="700">Global Exception &amp; Actuator</text>

    <!-- 4 Core Domain Service Pillars -->
    <!-- Pillar 1 -->
    <rect x="42" y="276" width="268" height="172" rx="12" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.6"/>
    <rect x="42" y="276" width="268" height="30" rx="12" fill="#7C3AED"/>
    <rect x="42" y="294" width="268" height="12" fill="#7C3AED"/>
    <text x="176" y="296" text-anchor="middle" fill="#FFF" font-size="12" font-weight="800">Beslenme &amp; Senkron Servisi</text>
    <g font-size="11" fill="#334155">
      <text x="56" y="326">• Mifflin-St Jeor BMR / TDEE Hesabı</text>
      <text x="56" y="347">• Kapalı Çevrim Kalori/Protein Senk.</text>
      <text x="56" y="368">• Supplement Takibi (Whey, Kreatin)</text>
      <text x="56" y="389">• Kreatin → +500 ml Oto-Su Kuralı</text>
      <text x="56" y="410">• Öğün &amp; Makro CRUD İşlemleri</text>
      <text x="56" y="434" fill="#6D28D9" font-weight="700" font-size="10.5">Hedef: &lt;300 ms Senkronizasyon</text>
    </g>

    <!-- Pillar 2 -->
    <rect x="326" y="276" width="268" height="172" rx="12" fill="#FFFFFF" stroke="#EC4899" stroke-width="1.6"/>
    <rect x="326" y="276" width="268" height="30" rx="12" fill="#DB2777"/>
    <rect x="326" y="294" width="268" height="12" fill="#DB2777"/>
    <text x="460" y="296" text-anchor="middle" fill="#FFF" font-size="12" font-weight="800">Egzersiz &amp; Biyomekanik Servisi</text>
    <g font-size="11" fill="#334155">
      <text x="340" y="326">• Dinamik Split (PPL / Upper-Lower)</text>
      <text x="340" y="347">• Brzycki 1RM &amp; Haftalık Hacim</text>
      <text x="340" y="368">• Progresif Aşırı Yükleme Önerisi</text>
      <text x="340" y="389">• Akıllı Egzersiz İkame Motoru</text>
      <text x="340" y="410">• Ainsworth MET + RPE Kalori Yakımı</text>
      <text x="340" y="434" fill="#BE185D" font-weight="700" font-size="10.5">876 Temizlenmiş Egzersiz Verisi</text>
    </g>

    <!-- Pillar 3 -->
    <rect x="610" y="276" width="272" height="172" rx="12" fill="#FFFFFF" stroke="#06B6D4" stroke-width="1.6"/>
    <rect x="610" y="276" width="272" height="30" rx="12" fill="#0891B2"/>
    <rect x="610" y="294" width="272" height="12" fill="#0891B2"/>
    <text x="746" y="296" text-anchor="middle" fill="#FFF" font-size="12" font-weight="800">Spring AI — RAG &amp; NLP Servisi</text>
    <g font-size="11" fill="#334155">
      <text x="624" y="326">• Alerjen Güvenlik Katmanı (%0 İhlal)</text>
      <text x="624" y="347">• ONNX all-MiniLM-L6-v2 Embedding</text>
      <text x="624" y="368">• ChromaDB Semantik Tarif Arama</text>
      <text x="624" y="389">• Serbest Metin Öğün NER Ayrıştırma</text>
      <text x="624" y="410">• Kiler Örtüşme &amp; Eksik Çıkarımı</text>
      <text x="624" y="434" fill="#0E7490" font-weight="700" font-size="10.5">P@5≥0.80 • NDCG@5≥0.82 • F1≥0.85</text>
    </g>

    <!-- Pillar 4 -->
    <rect x="898" y="276" width="268" height="172" rx="12" fill="#FFFFFF" stroke="#10B981" stroke-width="1.6"/>
    <rect x="898" y="276" width="268" height="30" rx="12" fill="#059669"/>
    <rect x="898" y="294" width="268" height="12" fill="#059669"/>
    <text x="1032" y="296" text-anchor="middle" fill="#FFF" font-size="12" font-weight="800">ILP Sepet Optimizasyon Servisi</text>
    <g font-size="11" fill="#334155">
      <text x="912" y="326">• Google OR-Tools (Java CBC Çözücü)</text>
      <text x="912" y="347">• Kiler Envanteri Stok Düşümü</text>
      <text x="912" y="368">• Bütçe Tavanı (B_max) Kısıtı</text>
      <text x="912" y="389">• Protein/₺ Maliyet Minimizasyonu</text>
      <text x="912" y="410">• Gevşetilmiş Kısıt (B Planı - R3)</text>
      <text x="912" y="434" fill="#047857" font-weight="700" font-size="10.5">%100 Bütçe Uyumu • ≥%15 Tasarruf</text>
    </g>

    <!-- Arrows to Data Layer -->
    <line x1="250" y1="464" x2="250" y2="508" stroke="#475569" stroke-width="2.2" marker-end="url(#arrS)"/>
    <line x1="746" y1="464" x2="660" y2="508" stroke="#7C3AED" stroke-width="2.2" marker-end="url(#arrV)"/>
    <line x1="1032" y1="464" x2="1010" y2="508" stroke="#475569" stroke-width="2.2" marker-end="url(#arrS)"/>

    <!-- LAYER 3: DATA & EXTERNAL LAYER -->
    <rect x="20" y="512" width="440" height="118" rx="14" fill="#F1F5F9" stroke="#334155" stroke-width="1.8"/>
    <text x="42" y="540" fill="#0F172A" font-size="13.5" font-weight="800">🗄️ SQLite İlişkisel Veritabanı (Spring Data JPA)</text>
    <text x="42" y="563" fill="#475569" font-size="11.5">• 12 Normalize Tablo: Kullanıcı, Profil, Alerjenler, Kiler,</text>
    <text x="42" y="581" fill="#475569" font-size="11.5">  Öğünler, Supplement, Antrenman/1RM Logları, Sepet</text>
    <text x="42" y="606" fill="#6D28D9" font-size="11" font-weight="700">Hafif, sunucusuz yerel depolama • JDBC + Hibernate Dialect</text>

    <rect x="480" y="512" width="360" height="118" rx="14" fill="#F5F3FF" stroke="#7C3AED" stroke-width="1.8"/>
    <text x="500" y="540" fill="#4C1D95" font-size="13.5" font-weight="800">🧠 ChromaDB Vektör Veritabanı</text>
    <text x="500" y="563" fill="#475569" font-size="11.5">• 3.320 Türkçe + Food.com Tarif Embedding'i</text>
    <text x="500" y="581" fill="#475569" font-size="11.5">• 384-boyutlu all-MiniLM-L6-v2 Vektörleri</text>
    <text x="500" y="606" fill="#7C3AED" font-size="11" font-weight="700">Kosinüs Benzerliği + Metadata Alerjen Filtresi</text>

    <rect x="860" y="512" width="328" height="118" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
    <text x="880" y="540" fill="#065F46" font-size="13.5" font-weight="800">🌐 Açık Veri &amp; Harici Entegrasyon</text>
    <text x="880" y="563" fill="#475569" font-size="11.5">• Open Food Facts API (TR Ürün/Alerjen)</text>
    <text x="880" y="581" fill="#475569" font-size="11.5">• Exercise-DB Görsel Form CDN</text>
    <text x="880" y="606" fill="#047857" font-size="11" font-weight="700">Docker Compose ile İzole Servis Ağı</text>
  </svg>
</div>
"""

# ==============================================================================
# 02. SPRING BOOT KATMAN VE PAKET YAPISI
# ==============================================================================
d02 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 2 — Java Spring Boot 3.x Katmanlı Mimari ve Paket Yapısı</div>
      <div class="diag-sub">com.nexusfit.api altında sorumlulukların ayrılması (Separation of Concerns) ve bağımlılık akışı</div>
    </div>
    <div class="diag-tag">Back-End • Katman &amp; Paket Tasarımı</div>
  </div>
  <div style="display:grid; grid-template-columns: 1.35fr 1fr; gap:22px; flex:1; align-items:stretch;">
    <!-- Left: 5 Horizontal Architecture Layers -->
    <div style="display:flex; flex-direction:column; gap:11px; justify-content:space-between;">
      <div style="background:#F5F3FF; border:1.8px solid #7C3AED; border-radius:12px; padding:12px 16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
          <b style="color:#4C1D95; font-size:13.5px;">1. Controller Katmanı (REST API Endpoints)</b>
          <span class="mono" style="font-size:11px; color:#6D28D9; font-weight:700;">@RestController</span>
        </div>
        <div style="font-size:11.5px; color:#334155;">AuthController • ProfileController • WorkoutController • NutritionController • RecipeRagController • ShoppingIlpController • SupplementController</div>
      </div>

      <div style="text-align:center; color:#7C3AED; font-weight:800; font-size:13px; margin:-6px 0;">↓ DTO Request / Response Doğrulama (@Valid) &amp; JWT SecurityContext ↓</div>

      <div style="background:#FDF2F8; border:1.8px solid #DB2777; border-radius:12px; padding:12px 16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
          <b style="color:#9D174D; font-size:13.5px;">2. Service Katmanı (İş Mantığı &amp; Kapalı Çevrim Kuralları)</b>
          <span class="mono" style="font-size:11px; color:#BE185D; font-weight:700;">@Service / @Transactional</span>
        </div>
        <div style="font-size:11.5px; color:#334155;">MetabolicService (Mifflin-St Jeor) • WorkoutPlanService (Split + İkame) • OneRmAnalyticsService (Brzycki) • ClosedLoopSyncService • SupplementSyncService (+500ml)</div>
      </div>

      <div style="text-align:center; color:#7C3AED; font-weight:800; font-size:13px; margin:-6px 0;">↓ AI / RAG / NLP &amp; ILP Optimizasyon Motor Çağrıları ↓</div>

      <div style="background:#ECFEFF; border:1.8px solid #0891B2; border-radius:12px; padding:12px 16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
          <b style="color:#155E75; font-size:13.5px;">3. AI &amp; Optimizasyon Motor Katmanı</b>
          <span class="mono" style="font-size:11px; color:#0E7490; font-weight:700;">Spring AI + OR-Tools</span>
        </div>
        <div style="font-size:11.5px; color:#334155;">AllergenGuardService (%0 ihlal) • ChromaRagRecipeEngine (all-MiniLM-L6-v2) • NlpMealParserService (NER) • OrToolsIlpBasketSolver (CBC + Relaxed Fallback)</div>
      </div>

      <div style="text-align:center; color:#7C3AED; font-weight:800; font-size:13px; margin:-6px 0;">↓ JPA Query / Vector Similarity Search ↓</div>

      <div style="background:#ECFDF5; border:1.8px solid #059669; border-radius:12px; padding:12px 16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
          <b style="color:#065F46; font-size:13.5px;">4. Repository / Data Access Katmanı</b>
          <span class="mono" style="font-size:11px; color:#047857; font-weight:700;">JpaRepository&lt;T, ID&gt;</span>
        </div>
        <div style="font-size:11.5px; color:#334155;">UserRepository • PantryRepository • MealLogRepository • ExerciseLogRepository • SupplementRepository • ShoppingListRepository • ChromaVectorStoreAdapter</div>
      </div>

      <div style="background:#F1F5F9; border:1.8px solid #334155; border-radius:12px; padding:11px 16px;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
          <b style="color:#0F172A; font-size:13.5px;">5. Model / Entity &amp; Veritabanı Katmanı</b>
          <span class="mono" style="font-size:11px; color:#334155; font-weight:700;">@Entity • SQLite + ChromaDB</span>
        </div>
        <div style="font-size:11.5px; color:#475569;">User, UserProfile, Allergen, PantryItem, Recipe, MealLog, SupplementLog, WorkoutPlan, Exercise, ExerciseLog, ShoppingList</div>
      </div>
    </div>

    <!-- Right: Package Tree -->
    <div style="background:#0F172A; color:#E2E8F0; border-radius:14px; padding:18px 20px; display:flex; flex-direction:column;">
      <div style="font-size:13px; font-weight:800; color:#C4B5FD; margin-bottom:12px; border-bottom:1px solid rgba(168,85,247,0.3); padding-bottom:8px;">
        📁 Maven Proje &amp; Paket Hiyerarşisi
      </div>
      <pre class="mono" style="font-size:11.5px; line-height:1.68; color:#E2E8F0; white-space:pre;">nexusfit-backend/
├── pom.xml <span style="color:#94A3B8;">(Spring Boot 3.3, AI, OR-Tools, SQLite)</span>
├── Dockerfile
└── src/main/java/com/nexusfit/api/
    ├── <span style="color:#C4B5FD;">NexusFitApplication.java</span>
    ├── <span style="color:#A78BFA;">config/</span>
    │   ├── SecurityConfig.java <span style="color:#94A3B8;">(JWT + CORS)</span>
    │   ├── ChromaVectorConfig.java
    │   └── OpenApiSwaggerConfig.java
    ├── <span style="color:#A78BFA;">security/</span>
    │   ├── JwtTokenProvider.java
    │   └── JwtAuthenticationFilter.java
    ├── <span style="color:#F472B6;">controller/</span>
    │   ├── AuthController.java
    │   ├── ProfileController.java
    │   ├── WorkoutController.java
    │   ├── NutritionController.java
    │   ├── RecipeRagController.java
    │   └── ShoppingIlpController.java
    ├── <span style="color:#67E8F9;">service/</span>
    │   ├── MetabolicService.java
    │   ├── ClosedLoopSyncService.java
    │   ├── OneRmAnalyticsService.java
    │   ├── ExerciseSubstitutionService.java
    │   └── SupplementService.java
    ├── <span style="color:#34D399;">ai/</span>
    │   ├── AllergenGuardService.java
    │   ├── ChromaRagRecipeService.java
    │   └── NlpMealParserService.java
    ├── <span style="color:#34D399;">optimization/</span>
    │   └── OrToolsIlpBasketService.java
    ├── <span style="color:#FCD34D;">repository/</span>  <span style="color:#94A3B8;">(Spring Data JPA)</span>
    ├── <span style="color:#FCD34D;">entity/</span>      <span style="color:#94A3B8;">(12 SQLite @Entity)</span>
    ├── <span style="color:#CBD5E1;">dto/</span>         <span style="color:#94A3B8;">(Java Records)</span>
    └── <span style="color:#FDA4AF;">exception/</span>   <span style="color:#94A3B8;">(GlobalExceptionHandler)</span></pre>
    </div>
  </div>
</div>
"""

# ==============================================================================
# 03. UML USE CASE DİYAGRAMI
# ==============================================================================
d03 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 3 — UML Kullanım Senaryosu (Use Case) Diyagramı</div>
      <div class="diag-sub">Aktörler, sistem sınırları ve &lt;&lt;include&gt;&gt; / &lt;&lt;extend&gt;&gt; ilişkileriyle temel kullanım senaryoları</div>
    </div>
    <div class="diag-tag">UML 2.5 • Use Case Diagram</div>
  </div>
  <svg width="100%" height="645" viewBox="0 0 1208 645">
    <defs>
      <marker id="arrDash" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto">
        <path d="M0,0 L8,3 L0,6" fill="none" stroke="#7C3AED" stroke-width="1.5"/>
      </marker>
    </defs>

    <!-- System Boundary -->
    <rect x="200" y="14" width="800" height="618" rx="16" fill="#FAF5FF" stroke="#6D28D9" stroke-width="2.2"/>
    <rect x="200" y="14" width="800" height="34" rx="16" fill="#4C1D95"/>
    <rect x="200" y="34" width="800" height="14" fill="#4C1D95"/>
    <text x="600" y="36" text-anchor="middle" fill="#FFF" font-size="13.5" font-weight="800">NEXUS FIT AI — Bütünleşik Beslenme, Egzersiz ve Alışveriş Sistemi</text>

    <!-- Actor Left: Kullanıcı (Sporcu) -->
    <g stroke="#3B0764" stroke-width="2.6" fill="none">
      <circle cx="88" cy="270" r="22" fill="#EDE9FE"/>
      <line x1="88" y1="292" x2="88" y2="352"/>
      <line x1="56" y1="312" x2="120" y2="312"/>
      <line x1="88" y1="352" x2="62" y2="396"/>
      <line x1="88" y1="352" x2="114" y2="396"/>
    </g>
    <text x="88" y="422" text-anchor="middle" fill="#0F172A" font-size="13.5" font-weight="800">Kullanıcı</text>
    <text x="88" y="438" text-anchor="middle" fill="#64748B" font-size="11">(Sporcu / Birey)</text>

    <!-- Actor Right Top: Spring AI & ChromaDB -->
    <g stroke="#0891B2" stroke-width="2.4" fill="none">
      <rect x="1050" y="155" width="136" height="68" rx="10" fill="#ECFEFF"/>
      <text x="1118" y="182" text-anchor="middle" fill="#155E75" font-size="11.5" font-weight="800" stroke="none">&lt;&lt;system&gt;&gt;</text>
      <text x="1118" y="200" text-anchor="middle" fill="#0E7490" font-size="12" font-weight="700" stroke="none">Spring AI &amp;</text>
      <text x="1118" y="215" text-anchor="middle" fill="#0E7490" font-size="12" font-weight="700" stroke="none">ChromaDB</text>
    </g>

    <!-- Actor Right Bottom: OR-Tools & Open Food Facts -->
    <g stroke="#059669" stroke-width="2.4" fill="none">
      <rect x="1050" y="420" width="136" height="68" rx="10" fill="#ECFDF5"/>
      <text x="1118" y="447" text-anchor="middle" fill="#065F46" font-size="11.5" font-weight="800" stroke="none">&lt;&lt;system&gt;&gt;</text>
      <text x="1118" y="465" text-anchor="middle" fill="#047857" font-size="12" font-weight="700" stroke="none">OR-Tools ILP &amp;</text>
      <text x="1118" y="480" text-anchor="middle" fill="#047857" font-size="12" font-weight="700" stroke="none">Open Food Facts</text>
    </g>

    <!-- Use Cases Column 1 (Primary User Actions) -->
    <g font-size="11.5" font-weight="700" text-anchor="middle" fill="#1E1B4B">
      <ellipse cx="370" cy="92" rx="135" ry="26" fill="#FFF" stroke="#7C3AED" stroke-width="1.8"/>
      <text x="370" y="96">UC-01: Kayıt / Giriş (JWT)</text>

      <ellipse cx="370" cy="162" rx="135" ry="26" fill="#FFF" stroke="#7C3AED" stroke-width="1.8"/>
      <text x="370" y="166">UC-02: Biyometrik Profil &amp; Alerjen</text>

      <ellipse cx="370" cy="236" rx="135" ry="26" fill="#FFF" stroke="#DB2777" stroke-width="1.8"/>
      <text x="370" y="240">UC-03: Antrenman Spliti Oluşturma</text>

      <ellipse cx="370" cy="310" rx="135" ry="26" fill="#FFF" stroke="#DB2777" stroke-width="1.8"/>
      <text x="370" y="314">UC-04: Set/Tekrar/RPE &amp; 1RM Kaydı</text>

      <ellipse cx="370" cy="384" rx="135" ry="26" fill="#FFF" stroke="#0891B2" stroke-width="1.8"/>
      <text x="370" y="388">UC-05: Kiler Envanteri &amp; RAG Tarif</text>

      <ellipse cx="370" cy="458" rx="135" ry="26" fill="#FFF" stroke="#0891B2" stroke-width="1.8"/>
      <text x="370" y="462">UC-06: Doğal Dil ile Öğün Kaydı</text>

      <ellipse cx="370" cy="528" rx="135" ry="26" fill="#FFF" stroke="#7C3AED" stroke-width="1.8"/>
      <text x="370" y="532">UC-07: Supplement &amp; Su Takibi</text>

      <ellipse cx="370" cy="592" rx="135" ry="26" fill="#FFF" stroke="#059669" stroke-width="1.8"/>
      <text x="370" y="596">UC-08: ILP Akıllı Sepet Oluşturma</text>
    </g>

    <!-- Use Cases Column 2 (Included / Extended System Behaviors) -->
    <g font-size="11.2" font-weight="700" text-anchor="middle" fill="#1E1B4B">
      <ellipse cx="810" cy="116" rx="148" ry="25" fill="#EDE9FE" stroke="#6D28D9" stroke-width="1.6"/>
      <text x="810" y="120">UC-09: BMR / TDEE &amp; Makro Hesabı</text>

      <ellipse cx="810" cy="212" rx="148" ry="25" fill="#FCE7F3" stroke="#DB2777" stroke-width="1.6"/>
      <text x="810" y="216">UC-10: Akıllı Egzersiz İkamesi</text>

      <ellipse cx="810" cy="298" rx="148" ry="25" fill="#FCE7F3" stroke="#DB2777" stroke-width="1.6"/>
      <text x="810" y="302">UC-11: Kapalı Çevrim Kalori/Protein</text>

      <ellipse cx="810" cy="388" rx="148" ry="25" fill="#CFFAFE" stroke="#0891B2" stroke-width="1.6"/>
      <text x="810" y="392">UC-12: Alerjen Güvenlik Doğrulama</text>

      <ellipse cx="810" cy="480" rx="148" ry="25" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.6"/>
      <text x="810" y="484">UC-13: Kreatin +500ml Su Güncelleme</text>

      <ellipse cx="810" cy="576" rx="148" ry="25" fill="#D1FAE5" stroke="#059669" stroke-width="1.6"/>
      <text x="810" y="580">UC-14: Gevşetilmiş Kısıt (B Planı)</text>
    </g>

    <!-- Actor Left Lines -->
    <g stroke="#475569" stroke-width="1.5">
      <line x1="122" y1="295" x2="236" y2="94"/>
      <line x1="122" y1="302" x2="236" y2="164"/>
      <line x1="122" y1="312" x2="236" y2="236"/>
      <line x1="122" y1="322" x2="236" y2="310"/>
      <line x1="122" y1="330" x2="236" y2="384"/>
      <line x1="122" y1="338" x2="236" y2="458"/>
      <line x1="122" y1="346" x2="236" y2="528"/>
      <line x1="122" y1="354" x2="236" y2="592"/>
    </g>

    <!-- Include / Extend Dashed Lines -->
    <g stroke="#7C3AED" stroke-width="1.5" stroke-dasharray="5,4" marker-end="url(#arrDash)">
      <line x1="504" y1="158" x2="660" y2="122"/>
      <line x1="662" y1="215" x2="506" y2="234"/>
      <line x1="505" y1="308" x2="660" y2="300"/>
      <line x1="505" y1="384" x2="660" y2="388"/>
      <line x1="664" y1="484" x2="504" y2="524"/>
      <line x1="662" y1="578" x2="506" y2="590"/>
    </g>
    <g font-size="10" font-weight="700" fill="#6D28D9" text-anchor="middle">
      <text x="582" y="130">&lt;&lt;include&gt;&gt;</text>
      <text x="582" y="216">&lt;&lt;extend&gt;&gt;</text>
      <text x="582" y="295">&lt;&lt;include&gt;&gt;</text>
      <text x="582" y="378">&lt;&lt;include&gt;&gt;</text>
      <text x="582" y="495">&lt;&lt;extend&gt;&gt;</text>
      <text x="582" y="574">&lt;&lt;extend&gt;&gt;</text>
    </g>

    <!-- Right System Actor Lines -->
    <g stroke="#0891B2" stroke-width="1.5">
      <line x1="958" y1="386" x2="1050" y2="200"/>
      <line x1="504" y1="454" x2="1050" y2="210" stroke-dasharray="3,3" opacity="0.7"/>
    </g>
    <g stroke="#059669" stroke-width="1.5">
      <line x1="958" y1="576" x2="1050" y2="472"/>
      <line x1="958" y1="392" x2="1050" y2="445" stroke-dasharray="3,3" opacity="0.7"/>
    </g>
  </svg>
</div>
"""

# ==============================================================================
# 04. VERİ TOPLAMA, TEMİZLEME VE VEKTÖRLEŞTİRME İŞ AKIŞI
# ==============================================================================
d04 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 4 — Veri Toplama, Ön İşleme, Alerjen Etiketleme ve Vektörleştirme İş Akışı</div>
      <div class="diag-sub">Gerçek veri kümeleri üzerinde uygulanan temizlik, regex/medyan doldurma, sızıntısız bölme ve indeksleme hattı</div>
    </div>
    <div class="diag-tag">Veri Yönetimi • ETL &amp; Embedding Pipeline</div>
  </div>
  <svg width="100%" height="600" viewBox="0 0 1208 600">
    <defs>
      <marker id="a4" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#7C3AED"/>
      </marker>
    </defs>

    <!-- Stage 1: Raw Sources -->
    <rect x="16" y="20" width="235" height="550" rx="14" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.8"/>
    <rect x="16" y="20" width="235" height="36" rx="14" fill="#334155"/>
    <rect x="16" y="42" width="235" height="14" fill="#334155"/>
    <text x="133" y="43" text-anchor="middle" fill="#FFF" font-size="12.5" font-weight="800">1. Ham Veri Kaynakları</text>

    <g font-size="11">
      <rect x="30" y="76" width="207" height="104" rx="10" fill="#FFF" stroke="#8B5CF6" stroke-width="1.5"/>
      <text x="42" y="98" fill="#4C1D95" font-weight="800" font-size="12">Türkçe Tarifler (JSON)</text>
      <text x="42" y="118" fill="#475569">• 3.320 yerel tarif</text>
      <text x="42" y="136" fill="#DC2626">• Porsiyon: %98.0 null</text>
      <text x="42" y="154" fill="#DC2626">• Hazırlık: %89.4 null (15 aykırı)</text>
      <text x="42" y="170" fill="#DC2626">• Pişirme: %54.0 null (9 aykırı)</text>

      <rect x="30" y="198" width="207" height="100" rx="10" fill="#FFF" stroke="#0891B2" stroke-width="1.5"/>
      <text x="42" y="220" fill="#155E75" font-weight="800" font-size="12">Food.com Recipes (CSV)</text>
      <text x="42" y="240" fill="#475569">• 231.637 tarif (294.5 MB)</text>
      <text x="42" y="258" fill="#475569">• 12 sütun + 7'li makro vektörü</text>
      <text x="42" y="276" fill="#475569">• Benchmark &amp; genişletme korpusu</text>

      <rect x="30" y="316" width="207" height="106" rx="10" fill="#FFF" stroke="#DB2777" stroke-width="1.5"/>
      <text x="42" y="338" fill="#9D174D" font-weight="800" font-size="12">Exercise-DB (JSON)</text>
      <text x="42" y="358" fill="#475569">• 876 egzersiz + 2 kareli görsel</text>
      <text x="42" y="376" fill="#DC2626">• Ekipman: 77 null (%8.8)</text>
      <text x="42" y="394" fill="#DC2626">• Mekanik: 87 null • Force: 30 null</text>
      <text x="42" y="410" fill="#475569">• MET değeri henüz atanmamış</text>

      <rect x="30" y="440" width="207" height="110" rx="10" fill="#FFF" stroke="#059669" stroke-width="1.5"/>
      <text x="42" y="462" fill="#065F46" font-weight="800" font-size="12">Open Food Facts (TR)</text>
      <text x="42" y="482" fill="#475569">• Barkod &amp; 100g besin tablosu</text>
      <text x="42" y="500" fill="#475569">• Resmi alerjen etiketleri</text>
      <text x="42" y="518" fill="#475569">• ILP sepet birim maliyet &amp;</text>
      <text x="42" y="534" fill="#475569">  protein/₺ modellemesi</text>
    </g>

    <!-- Arrows 1->2 -->
    <line x1="251" y1="295" x2="292" y2="295" stroke="#7C3AED" stroke-width="2.6" marker-end="url(#a4)"/>

    <!-- Stage 2: Cleaning & Imputation -->
    <rect x="298" y="20" width="286" height="550" rx="14" fill="#FAF5FF" stroke="#8B5CF6" stroke-width="1.8"/>
    <rect x="298" y="20" width="286" height="36" rx="14" fill="#6D28D9"/>
    <rect x="298" y="42" width="286" height="14" fill="#6D28D9"/>
    <text x="441" y="43" text-anchor="middle" fill="#FFF" font-size="12.5" font-weight="800">2. Temizleme &amp; Doldurma</text>

    <g font-size="11">
      <rect x="314" y="76" width="254" height="106" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="326" y="98" fill="#4C1D95" font-weight="800">A. Aykırı Değer &amp; Birim Düzeltme</text>
      <text x="326" y="118" fill="#334155">• 3600 sn gibi saniye→dk hataları</text>
      <text x="326" y="136" fill="#334155">  tespit edilip düzeltildi (24 kayıt)</text>
      <text x="326" y="154" fill="#334155">• Üst sınırlar: Hazırlık ≤120 dk,</text>
      <text x="326" y="170" fill="#334155">  Pişirme ≤180 dk</text>

      <rect x="314" y="198" width="254" height="114" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="326" y="220" fill="#4C1D95" font-weight="800">B. Regex + Kategori Medyanı</text>
      <text x="326" y="240" fill="#059669" font-weight="700">• 613 pişirme süresi &amp; 33 yöntem</text>
      <text x="326" y="256" fill="#059669" font-weight="700">  yapılış metninden Regex ile kurtarıldı</text>
      <text x="326" y="276" fill="#334155">• Kalan null'lar kategori medyanıyla</text>
      <text x="326" y="294" fill="#334155">  dolduruldu (Salata/İçecek = 0 dk)</text>

      <rect x="314" y="328" width="254" height="106" rx="10" fill="#FFF" stroke="#C4B5FD" stroke-width="1.5"/>
      <text x="326" y="350" fill="#4C1D95" font-weight="800">C. İzlenebilirlik (Provenance)</text>
      <text x="326" y="370" fill="#334155">• Her kayda <tspan class="mono">imputed_fields[]</tspan></text>
      <text x="326" y="388" fill="#334155">  denetim alanı eklendi</text>
      <text x="326" y="408" fill="#059669" font-weight="700">✓ Sonuç: Tüm temel sütunlarda %0 null</text>

      <rect x="314" y="450" width="254" height="100" rx="10" fill="#FFF" stroke="#F472B6" stroke-width="1.5"/>
      <text x="326" y="472" fill="#9D174D" font-weight="800">D. Egzersiz Temizliği &amp; MET</text>
      <text x="326" y="492" fill="#334155">• 77 ekipman → "body only"</text>
      <text x="326" y="510" fill="#334155">• Force/Mechanic kategori kuralları</text>
      <text x="326" y="528" fill="#059669" font-weight="700">• 876 egzersize Ainsworth MET eklendi</text>
    </g>

    <!-- Arrows 2->3 -->
    <line x1="584" y1="295" x2="625" y2="295" stroke="#7C3AED" stroke-width="2.6" marker-end="url(#a4)"/>

    <!-- Stage 3: Enrichment & Splitting -->
    <rect x="631" y="20" width="268" height="550" rx="14" fill="#ECFEFF" stroke="#0891B2" stroke-width="1.8"/>
    <rect x="631" y="20" width="268" height="36" rx="14" fill="#0E7490"/>
    <rect x="631" y="42" width="268" height="14" fill="#0E7490"/>
    <text x="765" y="43" text-anchor="middle" fill="#FFF" font-size="12.5" font-weight="800">3. Etiketleme &amp; Bölme</text>

    <g font-size="11">
      <rect x="647" y="76" width="236" height="148" rx="10" fill="#FFF" stroke="#67E8F9" stroke-width="1.5"/>
      <text x="659" y="98" fill="#155E75" font-weight="800">Alerjen Güvenlik Etiketleme</text>
      <text x="659" y="118" fill="#334155">• Süt/Laktoz: 2.048 tarif</text>
      <text x="659" y="136" fill="#334155">• Gluten: 1.924 tarif</text>
      <text x="659" y="154" fill="#334155">• Yumurta: 1.287 • Kuruyemiş: 570</text>
      <text x="659" y="172" fill="#334155">• Susam: 256 • Balık: 31 • Soya: 15</text>
      <text x="659" y="196" fill="#059669" font-weight="700">✓ 638 Tamamen Alerjensiz Tarif</text>

      <rect x="647" y="242" width="236" height="142" rx="10" fill="#FFF" stroke="#67E8F9" stroke-width="1.5"/>
      <text x="659" y="264" fill="#155E75" font-weight="800">Vektörleştirme (Embedding)</text>
      <text x="659" y="284" fill="#334155">• Malzeme metin normalizasyonu</text>
      <text x="659" y="302" fill="#334155">  (küçük harf, birim ayrıştırma)</text>
      <text x="659" y="322" fill="#6D28D9" font-weight="700">• Model: all-MiniLM-L6-v2 (384d)</text>
      <text x="659" y="340" fill="#334155">• L2-normalizasyon → Kosinüs</text>
      <text x="659" y="362" fill="#334155">• Kıyaslama için TF-IDF Matrisi</text>

      <rect x="647" y="402" width="236" height="148" rx="10" fill="#FFF" stroke="#F59E0B" stroke-width="1.5"/>
      <text x="659" y="424" fill="#92400E" font-weight="800">ML/NLP Veri Bölme (Sızıntısız)</text>
      <text x="659" y="444" fill="#334155">• Eğitim %70 | Doğrulama %15</text>
      <text x="659" y="462" fill="#334155">  | Test %15 (Stratified Group)</text>
      <text x="659" y="484" fill="#B45309" font-weight="700">🛡️ Veri Sızıntısı Önlemi:</text>
      <text x="659" y="502" fill="#334155">  Aynı tarif/varyant farklı kümelere</text>
      <text x="659" y="520" fill="#334155">  bölünmez; scaler yalnız Train'de</text>
      <text x="659" y="536" fill="#334155">  fit edilir.</text>
    </g>

    <!-- Arrows 3->4 -->
    <line x1="899" y1="200" x2="942" y2="200" stroke="#7C3AED" stroke-width="2.6" marker-end="url(#a4)"/>
    <line x1="899" y1="420" x2="942" y2="420" stroke="#7C3AED" stroke-width="2.6" marker-end="url(#a4)"/>

    <!-- Stage 4: Storage Outputs -->
    <rect x="948" y="20" width="244" height="550" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
    <rect x="948" y="20" width="244" height="36" rx="14" fill="#047857"/>
    <rect x="948" y="42" width="244" height="14" fill="#047857"/>
    <text x="1070" y="43" text-anchor="middle" fill="#FFF" font-size="12.5" font-weight="800">4. Hedef Depolama</text>

    <g font-size="11">
      <rect x="964" y="88" width="212" height="186" rx="12" fill="#FFF" stroke="#334155" stroke-width="1.6"/>
      <text x="978" y="114" fill="#0F172A" font-weight="800" font-size="12.5">🗄️ SQLite (İlişkisel)</text>
      <text x="978" y="138" fill="#475569">• recipes (3.320 kayıt)</text>
      <text x="978" y="158" fill="#475569">• exercises (876 kayıt)</text>
      <text x="978" y="178" fill="#475569">• market_products (OFF)</text>
      <text x="978" y="198" fill="#475569">• users, logs, pantry</text>
      <text x="978" y="226" fill="#047857" font-weight="700">ACID • Şifreli Hassas Alanlar</text>
      <text x="978" y="246" fill="#64748B" font-size="10">scripts/preprocess_datasets.py</text>

      <rect x="964" y="304" width="212" height="236" rx="12" fill="#FFF" stroke="#7C3AED" stroke-width="1.6"/>
      <text x="978" y="330" fill="#4C1D95" font-weight="800" font-size="12.5">🧠 ChromaDB (Vektör)</text>
      <text x="978" y="354" fill="#475569">• Koleksiyon: recipes_tr_v1</text>
      <text x="978" y="374" fill="#475569">• HNSW Kosinüs İndeksi</text>
      <text x="978" y="394" fill="#475569">• Metadata Filtre Alanları:</text>
      <text x="978" y="414" fill="#6D28D9" class="mono" font-size="10">  allergens, category,</text>
      <text x="978" y="432" fill="#6D28D9" class="mono" font-size="10">  cook_time, kcal</text>
      <text x="978" y="464" fill="#047857" font-weight="700">Sorgu Gecikmesi: &lt;150 ms</text>
      <text x="978" y="486" fill="#475569">Spring AI ChromaVectorStore</text>
      <text x="978" y="504" fill="#475569">ile doğrudan REST bağlantısı</text>
    </g>
  </svg>
</div>
"""

# ==============================================================================
# 05. ER (ENTITY-RELATIONSHIP) VERİTABANI DİYAGRAMI (SQLite)
# ==============================================================================
def er_table(x, y, w, title, color, fields):
    row_h = 19
    h = 30 + len(fields) * row_h + 8
    rows = ""
    for i, (key, name, dtype) in enumerate(fields):
        ry = y + 46 + i * row_h
        badge_col = "#7C3AED" if key == "PK" else ("#DB2777" if key == "FK" else "#94A3B8")
        key_txt = f'<text x="{x+10}" y="{ry}" fill="{badge_col}" font-size="9.5" font-weight="800" font-family="JetBrains Mono">{key}</text>' if key else ""
        rows += f'{key_txt}<text x="{x+34}" y="{ry}" fill="#0F172A" font-size="10.5" font-weight="600">{name}</text><text x="{x+w-10}" y="{ry}" text-anchor="end" fill="#64748B" font-size="9.5" font-family="JetBrains Mono">{dtype}</text>'
    return f"""
    <g>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFF" stroke="{color}" stroke-width="1.6"/>
      <rect x="{x}" y="{y}" width="{w}" height="28" rx="10" fill="{color}"/>
      <rect x="{x}" y="{y+18}" width="{w}" height="10" fill="{color}"/>
      <text x="{x+12}" y="{y+19}" fill="#FFF" font-size="11.5" font-weight="800" font-family="JetBrains Mono">{title}</text>
      {rows}
    </g>"""

er_svg = "".join([
    er_table(20, 14, 240, "users", "#4C1D95", [
        ("PK", "id", "INTEGER"), ("", "email", "TEXT UNIQUE"), ("", "password_hash", "TEXT"),
        ("", "full_name", "TEXT"), ("", "role", "TEXT"), ("", "created_at", "DATETIME")
    ]),
    er_table(305, 14, 265, "user_profiles", "#7C3AED", [
        ("PK", "id", "INTEGER"), ("FK", "user_id", "INT UNIQUE"), ("", "height_cm / weight_kg", "REAL"),
        ("", "age / gender", "INT / TEXT"), ("", "goal_type", "TEXT"), ("", "bmr / tdee_kcal", "REAL"),
        ("", "daily_protein_target_g", "REAL"), ("", "daily_water_target_ml", "INT"), ("", "weekly_budget_try", "REAL")
    ]),
    er_table(615, 14, 255, "user_allergens", "#DC2626", [
        ("PK", "id", "INTEGER"), ("FK", "user_id", "INTEGER"), ("", "allergen_code", "TEXT"),
        ("", "severity", "TEXT"), ("", "created_at", "DATETIME")
    ]),
    er_table(915, 14, 272, "pantry_items", "#0891B2", [
        ("PK", "id", "INTEGER"), ("FK", "user_id", "INTEGER"), ("", "ingredient_norm", "TEXT"),
        ("", "quantity", "REAL"), ("", "unit", "TEXT"), ("", "expires_at", "DATE"), ("", "updated_at", "DATETIME")
    ]),

    er_table(20, 245, 255, "workout_sessions", "#BE185D", [
        ("PK", "id", "INTEGER"), ("FK", "user_id", "INTEGER"), ("", "split_type", "TEXT"),
        ("", "session_date", "DATE"), ("", "duration_min", "INTEGER"), ("", "rpe_fatigue (1-10)", "INTEGER"),
        ("", "burned_kcal", "REAL"), ("", "protein_bonus_g", "REAL"), ("", "status", "TEXT")
    ]),
    er_table(315, 245, 260, "exercise_logs", "#DB2777", [
        ("PK", "id", "INTEGER"), ("FK", "session_id", "INTEGER"), ("FK", "exercise_id", "TEXT"),
        ("", "sets_count", "INTEGER"), ("", "reps_count", "INTEGER"), ("", "weight_kg", "REAL"),
        ("", "estimated_1rm_kg", "REAL"), ("", "volume_load_kg", "REAL"), ("", "is_substituted", "BOOLEAN")
    ]),
    er_table(615, 245, 255, "exercises", "#9D174D", [
        ("PK", "id", "TEXT"), ("", "name", "TEXT"), ("", "primary_muscle", "TEXT"),
        ("", "equipment", "TEXT"), ("", "level / mechanic", "TEXT"), ("", "force", "TEXT"),
        ("", "met_value", "REAL"), ("", "image_urls_json", "TEXT")
    ]),
    er_table(915, 245, 272, "recipes", "#0E7490", [
        ("PK", "id", "TEXT (TR-XXXX)"), ("", "title", "TEXT"), ("", "category / difficulty", "TEXT"),
        ("", "prep_min / cook_min", "INTEGER"), ("", "servings", "INTEGER"), ("", "ingredients_json", "TEXT"),
        ("", "allergens_json", "TEXT"), ("", "kcal / protein_g", "REAL"), ("", "chroma_doc_id", "TEXT")
    ]),

    er_table(20, 490, 265, "meal_logs", "#6D28D9", [
        ("PK", "id", "INTEGER"), ("FK", "user_id", "INTEGER"), ("FK", "recipe_id", "TEXT NULL"),
        ("", "raw_nlp_text", "TEXT"), ("", "kcal / protein_g", "REAL"), ("", "carbs_g / fat_g", "REAL"),
        ("", "logged_at", "DATETIME")
    ]),
    er_table(330, 490, 265, "supplement_logs", "#0284C7", [
        ("PK", "id", "INTEGER"), ("FK", "user_id", "INTEGER"), ("", "supplement_type", "TEXT"),
        ("", "dosage_g", "REAL"), ("", "protein_added_g", "REAL"), ("", "water_bonus_ml", "INTEGER"),
        ("", "logged_at", "DATETIME")
    ]),
    er_table(640, 490, 250, "shopping_lists", "#059669", [
        ("PK", "id", "INTEGER"), ("FK", "user_id", "INTEGER"), ("", "week_start_date", "DATE"),
        ("", "budget_limit_try", "REAL"), ("", "optimized_cost_try", "REAL"), ("", "baseline_cost_try", "REAL"),
        ("", "relaxed_mode", "BOOLEAN")
    ]),
    er_table(930, 490, 257, "shopping_list_items", "#047857", [
        ("PK", "id", "INTEGER"), ("FK", "list_id", "INTEGER"), ("", "product_name", "TEXT"),
        ("", "aisle", "TEXT"), ("", "quantity_units", "INTEGER"), ("", "unit_price_try", "REAL"),
        ("", "protein_g / checked", "REAL/BOOL")
    ]),
])

d05 = f"""
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 5 — İlişkisel Veritabanı ER (Entity–Relationship) Diyagramı (SQLite)</div>
      <div class="diag-sub">12 normalize tablo, birincil/yabancı anahtarlar (PK/FK), veri tipleri ve kardinalite (1:1, 1:N) ilişkileri</div>
    </div>
    <div class="diag-tag">Veritabanı Tasarımı • 3NF SQLite Şeması</div>
  </div>
  <svg width="100%" height="685" viewBox="0 0 1208 685">
    <!-- Relationship Connector Lines -->
    <g stroke="#64748B" stroke-width="1.7" fill="none">
      <!-- users 1:1 user_profiles -->
      <line x1="260" y1="68" x2="305" y2="68" stroke="#7C3AED"/>
      <text x="272" y="61" fill="#4C1D95" font-size="10" font-weight="800">1:1</text>
      <!-- users 1:N user_allergens -->
      <path d="M 140,170 L 140,218 L 742,218 L 742,147" stroke="#DC2626" stroke-dasharray="4,3"/>
      <text x="690" y="212" fill="#DC2626" font-size="10" font-weight="800">1:N</text>
      <!-- users 1:N pantry_items -->
      <path d="M 140,218 L 1050,218 L 1050,185" stroke="#0891B2" stroke-dasharray="4,3"/>
      <text x="1000" y="212" fill="#0891B2" font-size="10" font-weight="800">1:N</text>
      <!-- users 1:N workout_sessions -->
      <line x1="120" y1="170" x2="120" y2="245" stroke="#BE185D"/>
      <text x="126" y="208" fill="#BE185D" font-size="10" font-weight="800">1:N</text>
      <!-- workout_sessions 1:N exercise_logs -->
      <line x1="275" y1="330" x2="315" y2="330" stroke="#DB2777"/>
      <text x="285" y="323" fill="#DB2777" font-size="10" font-weight="800">1:N</text>
      <!-- exercises 1:N exercise_logs -->
      <line x1="615" y1="330" x2="575" y2="330" stroke="#9D174D"/>
      <text x="583" y="323" fill="#9D174D" font-size="10" font-weight="800">N:1</text>
      <!-- users 1:N meal_logs & supplement_logs & shopping_lists -->
      <path d="M 12,80 L 12,560 L 20,560" stroke="#6D28D9"/>
      <path d="M 140,468 L 140,490" stroke="#6D28D9" opacity="0.4"/>
      <path d="M 462,468 L 462,490" stroke="#0284C7"/>
      <path d="M 765,468 L 765,490" stroke="#059669"/>
      <line x1="12" y1="468" x2="765" y2="468" stroke="#64748B" stroke-dasharray="4,3"/>
      <text x="395" y="462" fill="#475569" font-size="10" font-weight="700">users.id (1:N) → meal_logs, supplement_logs, shopping_lists</text>
      <!-- shopping_lists 1:N shopping_list_items -->
      <line x1="890" y1="565" x2="930" y2="565" stroke="#059669"/>
      <text x="898" y="558" fill="#059669" font-size="10" font-weight="800">1:N</text>
      <!-- recipes 1:N meal_logs -->
      <path d="M 915,430 L 892,430 L 892,478 L 285,478 L 285,535" stroke="#0E7490" stroke-dasharray="3,3"/>
    </g>
    {er_svg}
  </svg>
</div>
"""

# ==============================================================================
# 06. UML CLASS (SINIF) DİYAGRAMI
# ==============================================================================
def uml_class(x, y, w, stereo, name, color, attrs, methods):
    lh = 16
    h_head = 40 if stereo else 28
    h_attr = max(24, len(attrs) * lh + 10)
    h_meth = max(24, len(methods) * lh + 10)
    h = h_head + h_attr + h_meth
    stereo_el = f'<text x="{x+w/2}" y="{y+15}" text-anchor="middle" fill="#DDD6FE" font-size="9.5" font-weight="700">{stereo}</text>' if stereo else ""
    name_y = y + 31 if stereo else y + 19
    a_rows = "".join(f'<text x="{x+10}" y="{y+h_head+15+i*lh}" fill="#334155" font-size="10" font-family="JetBrains Mono">{a}</text>' for i, a in enumerate(attrs))
    m_rows = "".join(f'<text x="{x+10}" y="{y+h_head+h_attr+15+i*lh}" fill="#0F172A" font-size="10" font-family="JetBrains Mono">{m}</text>' for i, m in enumerate(methods))
    return f"""
    <g>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#FFF" stroke="{color}" stroke-width="1.6"/>
      <rect x="{x}" y="{y}" width="{w}" height="{h_head}" rx="8" fill="{color}"/>
      <rect x="{x}" y="{y+h_head-8}" width="{w}" height="8" fill="{color}"/>
      {stereo_el}
      <text x="{x+w/2}" y="{name_y}" text-anchor="middle" fill="#FFF" font-size="12" font-weight="800">{name}</text>
      <line x1="{x}" y1="{y+h_head+h_attr}" x2="{x+w}" y2="{y+h_head+h_attr}" stroke="{color}" stroke-width="1" opacity="0.45"/>
      {a_rows}
      {m_rows}
    </g>"""

cls_svg = "".join([
    uml_class(20, 18, 268, "&lt;&lt;Entity&gt;&gt;", "UserProfile", "#4C1D95", [
        "- Long id", "- Double weightKg, heightCm", "- Integer age", "- GoalType goal",
        "- Set&lt;String&gt; allergens", "- Double bmr, tdeeKcal", "- Integer dailyWaterMl"
    ], [
        "+ calculateBmr(): double", "+ calculateTdee(): double", "+ addWaterBonus(int ml): void"
    ]),
    uml_class(325, 18, 285, "&lt;&lt;Entity&gt;&gt;", "WorkoutSession", "#BE185D", [
        "- Long id", "- LocalDate sessionDate", "- SplitType splitType", "- Integer durationMin",
        "- Integer rpeFatigue", "- Double burnedKcal", "- List&lt;ExerciseLog&gt; logs"
    ], [
        "+ computeMetBurn(double kg): double", "+ calcProteinBonus(): double", "+ totalVolumeKg(): double"
    ]),
    uml_class(648, 18, 260, "&lt;&lt;Entity&gt;&gt;", "ExerciseLog", "#DB2777", [
        "- Long id", "- String exerciseId", "- Integer sets, reps", "- Double weightKg",
        "- Double estimated1Rm", "- Boolean substituted"
    ], [
        "+ calcBrzycki1Rm(): double", "+ calcVolumeLoad(): double"
    ]),
    uml_class(944, 18, 245, "&lt;&lt;Entity&gt;&gt;", "SupplementLog", "#0284C7", [
        "- Long id", "- SupplementType type", "- Double dosageGrams",
        "- Double proteinGrams", "- Integer waterBonusMl"
    ], [
        "+ isCreatine(): boolean", "+ triggerWaterBonus(): int"
    ]),

    uml_class(20, 295, 275, "&lt;&lt;Service&gt;&gt;", "ClosedLoopSyncService", "#7C3AED", [
        "- ProfileRepository profileRepo", "- WorkoutRepository workoutRepo", "- MealLogRepository mealRepo"
    ], [
        "+ syncWorkoutToBudget(session): SyncDTO",
        "+ applyRpeProteinAdjustment(rpe): double",
        "+ getDailyBalance(userId): CockpitDTO"
    ]),
    uml_class(328, 295, 285, "&lt;&lt;Service&gt;&gt;", "ChromaRagRecipeService", "#0891B2", [
        "- ChromaVectorStore vectorStore", "- AllergenGuardService guard", "- EmbeddingModel miniLmModel"
    ], [
        "+ recommendByPantry(items, userId): List",
        "+ computeMissingIngredients(rec, p): List",
        "+ filterAllergens(recipes, set): List"
    ]),
    uml_class(646, 295, 270, "&lt;&lt;Service&gt;&gt;", "NlpMealParserService", "#0E7490", [
        "- ChatClient springAiClient", "- FoodFactRepository foodRepo"
    ], [
        "+ parseFreeText(String text): MealDTO",
        "+ extractEntitiesNer(text): List&lt;Item&gt;",
        "+ estimateMacros(items): MacroDTO"
    ]),
    uml_class(944, 295, 245, "&lt;&lt;Service&gt;&gt;", "OrToolsIlpBasketService", "#059669", [
        "- ProductRepository prodRepo", "- PantryRepository pantryRepo"
    ], [
        "+ optimize(missing, budget): CartDTO",
        "+ solveCbcModel(vars, c): Result",
        "+ solveRelaxedFallback(): CartDTO"
    ]),

    uml_class(20, 505, 365, "&lt;&lt;Service&gt;&gt;", "ExerciseSubstitutionService", "#9D174D", [
        "- ExerciseRepository exerciseRepo"
    ], [
        "+ findSubstitutes(exId, availableEq): List&lt;Exercise&gt;",
        "+ scoreBiomechanicalMatch(a, b): double"
    ]),
    uml_class(420, 505, 365, "&lt;&lt;Service&gt;&gt;", "AllergenGuardService", "#DC2626", [
        "- AllergenRuleEngine ruleEngine"
    ], [
        "+ isSafe(recipe, userAllergens): boolean",
        "+ auditZeroViolation(results): void"
    ]),
    uml_class(820, 505, 369, "&lt;&lt;Entity&gt;&gt;", "ShoppingList &amp; Item", "#047857", [
        "- Long id • Double budgetLimitTry", "- Double optimizedCostTry, savingsPct", "- Boolean relaxedConstraintUsed"
    ], [
        "+ deductPantryStock(pantry): List", "+ calculateSavingsVsBaseline(): double"
    ]),
])

d06 = f"""
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 6 — UML Sınıf (Class) Diyagramı (Java Spring Boot Alan Modeli &amp; Servisler)</div>
      <div class="diag-sub">Temel @Entity sınıfları, @Service iş mantığı sınıfları, metot imzaları ve sınıflar arası ilişkiler</div>
    </div>
    <div class="diag-tag">UML 2.5 • Class Diagram</div>
  </div>
  <svg width="100%" height="665" viewBox="0 0 1208 665">
    <defs>
      <marker id="arrC" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto">
        <path d="M0,0 L8,3 L0,6" fill="none" stroke="#64748B" stroke-width="1.5"/>
      </marker>
    </defs>
    <!-- Connectors -->
    <g stroke="#64748B" stroke-width="1.6" fill="none">
      <line x1="288" y1="110" x2="325" y2="110"/>
      <text x="295" y="103" fill="#475569" font-size="9.5" font-weight="700">1..*</text>
      <line x1="610" y1="100" x2="648" y2="100"/>
      <polygon points="610,100 618,95 626,100 618,105" fill="#BE185D" stroke="#BE185D"/>
      <line x1="154" y1="248" x2="154" y2="295" stroke-dasharray="4,3" marker-end="url(#arrC)"/>
      <line x1="467" y1="248" x2="210" y2="295" stroke-dasharray="4,3" marker-end="url(#arrC)"/>
      <line x1="470" y1="448" x2="550" y2="505" stroke-dasharray="4,3" marker-end="url(#arrC)"/>
      <line x1="1066" y1="452" x2="1066" y2="505" stroke-dasharray="4,3" marker-end="url(#arrC)"/>
      <line x1="778" y1="220" x2="250" y2="505" stroke-dasharray="3,4" opacity="0.5"/>
      <line x1="944" y1="125" x2="288" y2="190" stroke-dasharray="3,4" opacity="0.45"/>
    </g>
    {cls_svg}
  </svg>
</div>
"""

# ==============================================================================
# 07. UML SEQUENCE DİYAGRAMI 1 — ANTRENMAN, 1RM & KAPALI ÇEVRİM SENKRONİZASYON
# ==============================================================================
d07 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 7 — UML Sıralama (Sequence) Diyagramı 1: Antrenman Kaydı, Brzycki 1RM ve Kalori/Protein Senkronu</div>
      <div class="diag-sub">Kullanıcının set/tekrar/RPE kaydetmesinden kapalı çevrim bütçenin &lt;300 ms içinde güncellenmesine kadar etkileşim</div>
    </div>
    <div class="diag-tag">UML 2.5 • Sequence Diagram (1/2)</div>
  </div>
  <svg width="100%" height="625" viewBox="0 0 1208 625">
    <defs>
      <marker id="seqArr" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#4C1D95"/>
      </marker>
      <marker id="seqRet" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L8,3 L0,6" fill="none" stroke="#059669" stroke-width="1.6"/>
      </marker>
    </defs>

    <!-- Lifelines -->
    <g font-size="11.5" font-weight="800" text-anchor="middle">
      <rect x="26" y="16" width="142" height="44" rx="10" fill="#4C1D95"/>
      <text x="97" y="42" fill="#FFF">React SPA (UI)</text>
      <line x1="97" y1="60" x2="97" y2="600" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,5"/>

      <rect x="220" y="16" width="166" height="44" rx="10" fill="#7C3AED"/>
      <text x="303" y="42" fill="#FFF">WorkoutController</text>
      <line x1="303" y1="60" x2="303" y2="600" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,5"/>

      <rect x="438" y="16" width="166" height="44" rx="10" fill="#BE185D"/>
      <text x="521" y="42" fill="#FFF">WorkoutService</text>
      <line x1="521" y1="60" x2="521" y2="600" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,5"/>

      <rect x="656" y="16" width="166" height="44" rx="10" fill="#DB2777"/>
      <text x="739" y="42" fill="#FFF">OneRm &amp; MET Engine</text>
      <line x1="739" y1="60" x2="739" y2="600" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,5"/>

      <rect x="874" y="16" width="160" height="44" rx="10" fill="#0891B2"/>
      <text x="954" y="42" fill="#FFF">ClosedLoopSyncSvc</text>
      <line x1="954" y1="60" x2="954" y2="600" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,5"/>

      <rect x="1072" y="16" width="118" height="44" rx="10" fill="#0F172A"/>
      <text x="1131" y="42" fill="#FFF">SQLite DB</text>
      <line x1="1131" y1="60" x2="1131" y2="600" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,5"/>
    </g>

    <!-- Activation bars -->
    <rect x="297" y="92" width="12" height="472" rx="3" fill="#EDE9FE" stroke="#7C3AED"/>
    <rect x="515" y="132" width="12" height="404" rx="3" fill="#FCE7F3" stroke="#BE185D"/>
    <rect x="733" y="182" width="12" height="115" rx="3" fill="#FCE7F3" stroke="#DB2777"/>
    <rect x="948" y="344" width="12" height="148" rx="3" fill="#CFFAFE" stroke="#0891B2"/>

    <!-- Messages -->
    <g font-size="11" font-weight="600">
      <!-- 1 -->
      <line x1="97" y1="100" x2="294" y2="100" stroke="#4C1D95" stroke-width="2" marker-end="url(#seqArr)"/>
      <text x="195" y="92" text-anchor="middle" fill="#1E1B4B">1. POST /api/v1/workouts/complete (sets, reps, kg, RPE=8) + JWT</text>

      <!-- 2 -->
      <line x1="309" y1="142" x2="512" y2="142" stroke="#4C1D95" stroke-width="2" marker-end="url(#seqArr)"/>
      <text x="410" y="134" text-anchor="middle" fill="#1E1B4B">2. completeSession(userId, dto)</text>

      <!-- 3 -->
      <line x1="527" y1="190" x2="730" y2="190" stroke="#4C1D95" stroke-width="2" marker-end="url(#seqArr)"/>
      <text x="628" y="182" text-anchor="middle" fill="#1E1B4B">3. calcBrzycki1RM(55kg, 8) &amp; calcMetBurn(6.0, 55dk)</text>

      <!-- 4 -->
      <line x1="733" y1="286" x2="530" y2="286" stroke="#059669" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#seqRet)"/>
      <text x="632" y="277" text-anchor="middle" fill="#047857">4. 1RM=68.3kg (+2.5kg öneri), burned=465 kcal, hacim=14.820kg</text>

      <!-- Self note on 1RM -->
      <rect x="756" y="206" width="175" height="52" rx="8" fill="#FFFBEB" stroke="#F59E0B"/>
      <text x="765" y="224" fill="#92400E" font-size="10" font-weight="700">Brzycki + Ainsworth MET</text>
      <text x="765" y="240" fill="#78350F" font-size="9.5" class="mono">1RM = W/(1.0278-0.0278R)</text>
      <text x="765" y="253" fill="#78350F" font-size="9.5" class="mono">kcal = MET*3.5*kg/200*t</text>

      <!-- 5 Save workout -->
      <line x1="527" y1="322" x2="1128" y2="322" stroke="#4C1D95" stroke-width="2" marker-end="url(#seqArr)"/>
      <text x="820" y="314" text-anchor="middle" fill="#1E1B4B">5. INSERT INTO workout_sessions &amp; exercise_logs (@Transactional)</text>

      <!-- 6 Trigger Closed-Loop Sync -->
      <line x1="527" y1="364" x2="945" y2="364" stroke="#4C1D95" stroke-width="2" marker-end="url(#seqArr)"/>
      <text x="736" y="356" text-anchor="middle" fill="#0E7490" font-weight="800">6. syncEnergyAndProtein(userId, burned=465kcal, rpe=8)</text>

      <!-- 7 Read & Update daily balance -->
      <line x1="960" y1="414" x2="1128" y2="414" stroke="#4C1D95" stroke-width="2" marker-end="url(#seqArr)"/>
      <text x="1044" y="405" text-anchor="middle" fill="#1E1B4B">7. UPDATE daily_budget (+465 kcal, +16g P)</text>

      <line x1="1128" y1="448" x2="962" y2="448" stroke="#059669" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#seqRet)"/>
      <text x="1044" y="440" text-anchor="middle" fill="#047857">8. Committed (2.845 kcal / 135g P)</text>

      <!-- 9 Return sync DTO -->
      <line x1="948" y1="486" x2="530" y2="486" stroke="#059669" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#seqRet)"/>
      <text x="738" y="478" text-anchor="middle" fill="#047857">9. ClosedLoopSyncDTO (yeni kalan kalori &amp; protein hedefi)</text>

      <!-- 10 Return to Controller -->
      <line x1="515" y1="526" x2="312" y2="526" stroke="#059669" stroke-width="1.8" stroke-dasharray="6,4" marker-end="url(#seqRet)"/>
      <text x="412" y="518" text-anchor="middle" fill="#047857">10. WorkoutSummaryResponseDTO</text>

      <!-- 11 HTTP 200 to React -->
      <line x1="297" y1="558" x2="100" y2="558" stroke="#059669" stroke-width="2.2" stroke-dasharray="6,4" marker-end="url(#seqRet)"/>
      <text x="198" y="550" text-anchor="middle" fill="#047857" font-weight="800">11. HTTP 200 OK (JSON) — Toplam Gecikme: ~42 ms (&lt;300 ms Hedefi ✓)</text>
    </g>
  </svg>
</div>
"""

render_html("diag_01_system_architecture", d01, 1320, 770)
render_html("diag_02_springboot_layers", d02, 1320, 750)
render_html("diag_03_use_case", d03, 1320, 770)
render_html("diag_04_data_pipeline", d04, 1320, 730)
render_html("diag_05_er_diagram", d05, 1320, 810)
render_html("diag_06_class_diagram", d06, 1320, 790)
render_html("diag_07_sequence_workout_sync", d07, 1320, 750)
