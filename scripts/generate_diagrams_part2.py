"""
BLG403 - Profesyonel Teknik ve UML Diyagram Üreticisi (Bölüm 2: Diyagram 08 - 14)
Sequence 2 (RAG+ILP), Activity (NLP), State, Component+DFD, Gantt, DevOps Pipeline, UI Nav Flow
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
  background: #FFFFFF; color: #0F172A; padding: 26px 30px;
}
.diag-wrap {
  width: 100%; height: 100%; background: #FFFFFF;
  border: 1.5px solid #E2E8F0; border-radius: 16px; padding: 22px 26px;
  display: flex; flex-direction: column;
}
.diag-header {
  display: flex; align-items: center; justify-content: space-between;
  padding-bottom: 12px; margin-bottom: 16px; border-bottom: 2px solid #EDE9FE;
}
.diag-title { font-size: 19px; font-weight: 800; color: #3B0764; letter-spacing: -0.3px; }
.diag-sub { font-size: 11.5px; color: #64748B; margin-top: 2px; }
.diag-tag {
  background: #F5F3FF; color: #6D28D9; border: 1px solid #DDD6FE;
  padding: 5px 12px; border-radius: 999px; font-size: 11px; font-weight: 700;
}
.mono { font-family: 'JetBrains Mono', monospace; }
"""


def render_html(name, html_body, width=1320, height=760):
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
# 08. UML SEQUENCE DİYAGRAMI 2 — RAG TARİF + ALERJEN KALKANI + OR-TOOLS ILP SEPET
# ==============================================================================
d08 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 8 — UML Sıralama (Sequence) Diyagramı 2: Alerjen Kalkanlı RAG Tarif &amp; OR-Tools ILP Sepet</div>
      <div class="diag-sub">Kiler envanteriyle ChromaDB semantik taraması, eksik çıkarımı ve sıkı bütçede gevşetilmiş kısıt (alt) senaryosu</div>
    </div>
    <div class="diag-tag">UML 2.5 • Sequence Diagram (2/2)</div>
  </div>
  <svg width="100%" height="645" viewBox="0 0 1208 645">
    <defs>
      <marker id="sa2" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#4C1D95"/>
      </marker>
      <marker id="sr2" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L8,3 L0,6" fill="none" stroke="#059669" stroke-width="1.6"/>
      </marker>
    </defs>

    <!-- Lifelines -->
    <g font-size="11.5" font-weight="800" text-anchor="middle">
      <rect x="20" y="12" width="136" height="44" rx="10" fill="#4C1D95"/>
      <text x="88" y="38" fill="#FFF">React SPA (UI)</text>
      <line x1="88" y1="56" x2="88" y2="625" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5,5"/>

      <rect x="200" y="12" width="160" height="44" rx="10" fill="#7C3AED"/>
      <text x="280" y="38" fill="#FFF">Recipe &amp; Cart API</text>
      <line x1="280" y1="56" x2="280" y2="625" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5,5"/>

      <rect x="404" y="12" width="160" height="44" rx="10" fill="#DC2626"/>
      <text x="484" y="38" fill="#FFF">AllergenGuardSvc</text>
      <line x1="484" y1="56" x2="484" y2="625" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5,5"/>

      <rect x="608" y="12" width="168" height="44" rx="10" fill="#0891B2"/>
      <text x="692" y="38" fill="#FFF">ChromaDB + MiniLM</text>
      <line x1="692" y1="56" x2="692" y2="625" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5,5"/>

      <rect x="820" y="12" width="174" height="44" rx="10" fill="#059669"/>
      <text x="907" y="38" fill="#FFF">OR-Tools ILP Solver</text>
      <line x1="907" y1="56" x2="907" y2="625" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5,5"/>

      <rect x="1038" y="12" width="146" height="44" rx="10" fill="#0F172A"/>
      <text x="1111" y="38" fill="#FFF">SQLite (Pantry/Cart)</text>
      <line x1="1111" y1="56" x2="1111" y2="625" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5,5"/>
    </g>

    <!-- Alt Fragment for ILP Relaxation -->
    <rect x="245" y="382" width="710" height="162" rx="10" fill="#FFFBEB" fill-opacity="0.65" stroke="#D97706" stroke-width="1.6"/>
    <rect x="245" y="382" width="142" height="24" rx="6" fill="#D97706"/>
    <text x="316" y="398" text-anchor="middle" fill="#FFF" font-size="10.5" font-weight="800">alt [ILP Çözüm Durumu]</text>
    <line x1="245" y1="458" x2="955" y2="458" stroke="#D97706" stroke-width="1.3" stroke-dasharray="6,4"/>
    <text x="260" y="422" fill="#047857" font-size="10.5" font-weight="800">[OPTIMAL — Bütçe &amp; Protein Sağlandı]</text>
    <text x="260" y="476" fill="#B45309" font-size="10.5" font-weight="800">[INFEASIBLE — Sıkı Bütçe (Risk R3 B Planı)]</text>

    <!-- Messages -->
    <g font-size="10.8" font-weight="600">
      <line x1="88" y1="90" x2="276" y2="90" stroke="#4C1D95" stroke-width="2" marker-end="url(#sa2)"/>
      <text x="182" y="83" text-anchor="middle">1. POST /recipes/recommend (kiler, bütçe)</text>

      <line x1="280" y1="126" x2="480" y2="126" stroke="#DC2626" stroke-width="2" marker-end="url(#sa2)"/>
      <text x="380" y="119" text-anchor="middle" fill="#991B1B">2. getHardAllergenFilter(userId)</text>

      <line x1="484" y1="158" x2="284" y2="158" stroke="#059669" stroke-width="1.7" stroke-dasharray="5,4" marker-end="url(#sr2)"/>
      <text x="384" y="151" text-anchor="middle" fill="#047857">3. exclude=[sut_laktoz, kuruyemis]</text>

      <line x1="280" y1="194" x2="688" y2="194" stroke="#0891B2" stroke-width="2" marker-end="url(#sa2)"/>
      <text x="484" y="187" text-anchor="middle" fill="#155E75">4. embed(kiler) + cosineSearch(topK=5, where: allergen NOT IN exclude)</text>

      <line x1="692" y1="230" x2="284" y2="230" stroke="#059669" stroke-width="1.7" stroke-dasharray="5,4" marker-end="url(#sr2)"/>
      <text x="488" y="223" text-anchor="middle" fill="#047857">5. Top-5 Güvenli Tarif (%0 Alerjen İhlali) + Eksik Malzeme Listesi</text>

      <line x1="280" y1="274" x2="1107" y2="274" stroke="#4C1D95" stroke-width="2" marker-end="url(#sa2)"/>
      <text x="694" y="267" text-anchor="middle">6. deductPantryInventory(userId, weeklyMissingItems)</text>

      <line x1="1111" y1="306" x2="284" y2="306" stroke="#059669" stroke-width="1.7" stroke-dasharray="5,4" marker-end="url(#sr2)"/>
      <text x="696" y="299" text-anchor="middle" fill="#047857">7. Net Eksik Kalemler + Ürün Fiyat/Protein Matrisi</text>

      <line x1="280" y1="348" x2="903" y2="348" stroke="#059669" stroke-width="2.2" marker-end="url(#sa2)"/>
      <text x="592" y="341" text-anchor="middle" fill="#065F46" font-weight="800">8. solveCbcIlp(min Σ c_i·x_i, s.t. Σ p_i·x_i ≥ P_hedef, Σ c_i·x_i ≤ 550₺)</text>

      <!-- Optimal branch -->
      <line x1="907" y1="440" x2="284" y2="440" stroke="#059669" stroke-width="1.9" stroke-dasharray="5,4" marker-end="url(#sr2)"/>
      <text x="595" y="433" text-anchor="middle" fill="#047857" font-weight="700">9a. Optimize Sepet: 492 ₺ (%23.1 tasarruf, %100 protein, 64 ms)</text>

      <!-- Infeasible branch -->
      <line x1="907" y1="504" x2="907" y2="520" stroke="#D97706" stroke-width="1.8"/>
      <text x="625" y="502" text-anchor="middle" fill="#B45309">9b. Protein alt sınırını %10 gevşet → En ekonomik geçerli sepeti çöz (relaxed=true)</text>
      <line x1="907" y1="526" x2="284" y2="526" stroke="#D97706" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#sr2)"/>

      <!-- Save & Return -->
      <line x1="280" y1="572" x2="1107" y2="572" stroke="#4C1D95" stroke-width="1.8" marker-end="url(#sa2)"/>
      <text x="694" y="565" text-anchor="middle">10. SAVE shopping_lists &amp; shopping_list_items</text>

      <line x1="280" y1="608" x2="92" y2="608" stroke="#059669" stroke-width="2.2" stroke-dasharray="5,4" marker-end="url(#sr2)"/>
      <text x="186" y="601" text-anchor="middle" fill="#047857" font-weight="800">11. HTTP 200 OK (Tarif + ILP Sepet)</text>
    </g>
  </svg>
</div>
"""

# ==============================================================================
# 09. UML ACTIVITY DİYAGRAMI — DOĞAL DİL ÖĞÜN & SUPPLEMENT KAYIT AKIŞI
# ==============================================================================
d09 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 9 — UML Aktivite (Activity) Diyagramı: Doğal Dil Öğün &amp; Akıllı Supplement İş Akışı</div>
      <div class="diag-sub">Serbest metin girişinden NER ayrıştırmasına, kreatin +500 ml su kuralına ve canlı kokpit güncellemesine kadar</div>
    </div>
    <div class="diag-tag">UML 2.5 • Activity Diagram</div>
  </div>
  <svg width="100%" height="585" viewBox="0 0 1208 585">
    <defs>
      <marker id="actA" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#6D28D9"/>
      </marker>
    </defs>

    <!-- Swimlanes -->
    <rect x="16" y="14" width="1176" height="175" rx="12" fill="#FAF5FF" stroke="#DDD6FE" stroke-width="1.5"/>
    <rect x="16" y="198" width="1176" height="212" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="16" y="419" width="1176" height="150" rx="12" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>

    <text x="32" y="38" fill="#5B21B6" font-size="12" font-weight="800">KULLANICI / REACT UI</text>
    <text x="32" y="222" fill="#334155" font-size="12" font-weight="800">SPRING BOOT + SPRING AI (NER &amp; KURALLAR)</text>
    <text x="32" y="443" fill="#065F46" font-size="12" font-weight="800">SQLITE VERİTABANI &amp; KAPALI ÇEVRİM SENKRON</text>

    <!-- Start Node -->
    <circle cx="72" cy="108" r="14" fill="#4C1D95"/>
    <line x1="86" y1="108" x2="132" y2="108" stroke="#6D28D9" stroke-width="2.2" marker-end="url(#actA)"/>

    <!-- Action 1 -->
    <rect x="136" y="74" width="235" height="68" rx="14" fill="#FFF" stroke="#7C3AED" stroke-width="2"/>
    <text x="253" y="102" text-anchor="middle" fill="#1E1B4B" font-size="12" font-weight="700">Serbest Metin Öğün / Takviye Gir</text>
    <text x="253" y="122" text-anchor="middle" fill="#64748B" font-size="10.5">"180g tavuk, bulgur, 5g kreatin, 1 ölçek whey"</text>

    <!-- Arrow down to Spring AI -->
    <path d="M 253,142 L 253,262" stroke="#6D28D9" stroke-width="2.2" marker-end="url(#actA)"/>

    <!-- Action 2: NLP NER -->
    <rect x="136" y="266" width="235" height="72" rx="14" fill="#EDE9FE" stroke="#6D28D9" stroke-width="2"/>
    <text x="253" y="294" text-anchor="middle" fill="#3B0764" font-size="12" font-weight="800">Spring AI NER Ayrıştırma</text>
    <text x="253" y="313" text-anchor="middle" fill="#4C1D95" font-size="10.5">Besin adı, gramaj, porsiyon ve</text>
    <text x="253" y="327" text-anchor="middle" fill="#4C1D95" font-size="10.5">takviye varlıklarını çıkar (F1≥0.85)</text>

    <line x1="371" y1="302" x2="430" y2="302" stroke="#6D28D9" stroke-width="2.2" marker-end="url(#actA)"/>

    <!-- Decision 1: Güven Skoru / Alerjen? -->
    <polygon points="484,258 538,302 484,346 430,302" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>
    <text x="484" y="299" text-anchor="middle" fill="#92400E" font-size="10.5" font-weight="800">Ayrıştırma</text>
    <text x="484" y="313" text-anchor="middle" fill="#92400E" font-size="10.5" font-weight="800">Geçerli mi?</text>

    <!-- No branch back to UI -->
    <path d="M 484,258 L 484,108 L 570,108" fill="none" stroke="#DC2626" stroke-width="2" marker-end="url(#actA)"/>
    <text x="494" y="176" fill="#DC2626" font-size="10.5" font-weight="700">[Hayır / Belirsiz]</text>
    <rect x="574" y="76" width="215" height="64" rx="14" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.8"/>
    <text x="681" y="104" text-anchor="middle" fill="#991B1B" font-size="11.5" font-weight="700">Kullanıcıdan Hızlı Onay /</text>
    <text x="681" y="122" text-anchor="middle" fill="#991B1B" font-size="11.5" font-weight="700">Porsiyon Düzeltmesi İste</text>
    <path d="M 681,140 L 681,226 L 315,226 L 315,262" fill="none" stroke="#DC2626" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#actA)"/>

    <!-- Yes branch -> Macro lookup & Decision 2 (Creatine?) -->
    <line x1="538" y1="302" x2="612" y2="302" stroke="#059669" stroke-width="2.2" marker-end="url(#actA)"/>
    <text x="572" y="293" text-anchor="middle" fill="#059669" font-size="10.5" font-weight="700">[Evet]</text>

    <rect x="616" y="266" width="205" height="72" rx="14" fill="#FFF" stroke="#0891B2" stroke-width="2"/>
    <text x="718" y="294" text-anchor="middle" fill="#155E75" font-size="12" font-weight="800">Makro &amp; Kalori Eşleştirme</text>
    <text x="718" y="313" text-anchor="middle" fill="#475569" font-size="10.5">Open Food Facts + TR Tablo</text>
    <text x="718" y="328" text-anchor="middle" fill="#475569" font-size="10.5">(MAE ≤ 45 kcal)</text>

    <line x1="821" y1="302" x2="876" y2="302" stroke="#6D28D9" stroke-width="2.2" marker-end="url(#actA)"/>

    <!-- Decision 2: Kreatin / Whey içeriyor mu? -->
    <polygon points="934,256 992,302 934,348 876,302" fill="#CFFAFE" stroke="#0891B2" stroke-width="2"/>
    <text x="934" y="299" text-anchor="middle" fill="#155E75" font-size="10.2" font-weight="800">Kreatin /</text>
    <text x="934" y="313" text-anchor="middle" fill="#155E75" font-size="10.2" font-weight="800">Whey var mı?</text>

    <!-- Creatine YES branch -->
    <line x1="992" y1="302" x2="1032" y2="302" stroke="#0891B2" stroke-width="2" marker-end="url(#actA)"/>
    <text x="1012" y="292" text-anchor="middle" fill="#0E7490" font-size="10" font-weight="700">[Evet]</text>
    <rect x="1036" y="256" width="142" height="92" rx="12" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.8"/>
    <text x="1107" y="282" text-anchor="middle" fill="#075985" font-size="11" font-weight="800">Supplement Kuralı</text>
    <text x="1107" y="302" text-anchor="middle" fill="#0369A1" font-size="10.2">• Whey → +25g P</text>
    <text x="1107" y="320" text-anchor="middle" fill="#0369A1" font-size="10.2" font-weight="700">• Kreatin → +500ml</text>
    <text x="1107" y="336" text-anchor="middle" fill="#0369A1" font-size="10.2">  Su Hedefi</text>

    <!-- Merge down to SQLite -->
    <path d="M 934,348 L 934,492 L 882,492" fill="none" stroke="#6D28D9" stroke-width="2" marker-end="url(#actA)"/>
    <path d="M 1107,348 L 1107,492 L 882,492" fill="none" stroke="#0284C7" stroke-width="2" marker-end="url(#actA)"/>

    <rect x="598" y="458" width="280" height="68" rx="14" fill="#FFF" stroke="#059669" stroke-width="2"/>
    <text x="738" y="486" text-anchor="middle" fill="#065F46" font-size="12" font-weight="800">SQLite Kayıt &amp; Günlük Bütçe Güncelle</text>
    <text x="738" y="506" text-anchor="middle" fill="#475569" font-size="10.5">meal_logs + supplement_logs + kalan kalori/protein</text>

    <!-- Return up to UI Refresh & End -->
    <path d="M 598,492 L 990,492" stroke="none"/>
    <path d="M 598,492 L 1030,492" stroke="none"/>
    <path d="M 598,492 L 380,492 L 380,506" stroke="none"/>
    <line x1="598" y1="492" x2="365" y2="492" stroke="#059669" stroke-width="2.2" marker-end="url(#actA)"/>

    <rect x="136" y="458" width="224" height="68" rx="14" fill="#D1FAE5" stroke="#059669" stroke-width="2"/>
    <text x="248" y="486" text-anchor="middle" fill="#065F46" font-size="12" font-weight="800">Kokpit Halkalarını Yenile</text>
    <text x="248" y="506" text-anchor="middle" fill="#047857" font-size="10.5">Kalori, Protein &amp; Su Halkası Anlık</text>

    <line x1="136" y1="492" x2="90" y2="492" stroke="#059669" stroke-width="2.2" marker-end="url(#actA)"/>
    <!-- End node -->
    <circle cx="72" cy="492" r="14" fill="none" stroke="#065F46" stroke-width="2.5"/>
    <circle cx="72" cy="492" r="8" fill="#065F46"/>
  </svg>
</div>
"""

# ==============================================================================
# 10. UML STATE (DURUM) DİYAGRAMI (ANTRENMAN OTURUMU & ILP ALIŞVERİŞ SEPETİ)
# ==============================================================================
d10 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 10 — UML Durum (State) Diyagramları: Antrenman Oturumu ve ILP Alışveriş Sepeti</div>
      <div class="diag-sub">İki temel sistem varlığının yaşam döngüsü, durum geçiş olayları ve hata/alternatif dallanmaları</div>
    </div>
    <div class="diag-tag">UML 2.5 • State Machine Diagram</div>
  </div>
  <div style="display:grid; grid-template-columns:1fr; gap:18px; flex:1;">
    <!-- State Machine A -->
    <div style="border:1.5px solid #FBCFE8; background:#FDF2F8; border-radius:14px; padding:14px 18px;">
      <div style="font-size:13px; font-weight:800; color:#9D174D; margin-bottom:6px;">(A) Antrenman Oturumu Durum Makinesi (WorkoutSession)</div>
      <svg width="100%" height="232" viewBox="0 0 1160 232">
        <defs><marker id="stA" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#BE185D"/></marker></defs>
        <circle cx="26" cy="96" r="11" fill="#9D174D"/>
        <line x1="37" y1="96" x2="82" y2="96" stroke="#BE185D" stroke-width="2" marker-end="url(#stA)"/>

        <rect x="86" y="64" width="155" height="64" rx="14" fill="#FFF" stroke="#DB2777" stroke-width="2"/>
        <text x="163" y="92" text-anchor="middle" fill="#831843" font-size="12" font-weight="800">PLANLANDI</text>
        <text x="163" y="110" text-anchor="middle" fill="#64748B" font-size="10">Split &amp; Hedef Set Hazır</text>

        <line x1="241" y1="96" x2="325" y2="96" stroke="#BE185D" stroke-width="2" marker-end="url(#stA)"/>
        <text x="283" y="86" text-anchor="middle" fill="#9D174D" font-size="10" font-weight="700">başlat()</text>

        <rect x="329" y="64" width="180" height="64" rx="14" fill="#FCE7F3" stroke="#BE185D" stroke-width="2.2"/>
        <text x="419" y="92" text-anchor="middle" fill="#831843" font-size="12" font-weight="800">AKTİF ANTRENMAN</text>
        <text x="419" y="110" text-anchor="middle" fill="#9D174D" font-size="10">Set / Tekrar / Ağırlık Kaydı</text>

        <!-- Substitution sub-loop -->
        <path d="M 380,128 L 380,172 L 420,172" fill="none" stroke="#D97706" stroke-width="1.8" marker-end="url(#stA)"/>
        <text x="315" y="160" fill="#B45309" font-size="10" font-weight="700">aletDolu()</text>
        <rect x="424" y="152" width="195" height="44" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="1.8"/>
        <text x="521" y="172" text-anchor="middle" fill="#92400E" font-size="11" font-weight="800">AKILLI İKAME SEÇİMİ</text>
        <text x="521" y="187" text-anchor="middle" fill="#B45309" font-size="9.5">Aynı kas lifi alternatifi</text>
        <path d="M 480,152 L 480,132" fill="none" stroke="#D97706" stroke-width="1.8" marker-end="url(#stA)"/>
        <text x="530" y="145" fill="#B45309" font-size="9.5" font-weight="700">onayla()</text>

        <line x1="509" y1="96" x2="628" y2="96" stroke="#BE185D" stroke-width="2" marker-end="url(#stA)"/>
        <text x="568" y="86" text-anchor="middle" fill="#9D174D" font-size="10" font-weight="700">bitir(RPE)</text>

        <rect x="632" y="64" width="185" height="64" rx="14" fill="#FFF" stroke="#7C3AED" stroke-width="2"/>
        <text x="724" y="92" text-anchor="middle" fill="#4C1D95" font-size="12" font-weight="800">TAMAMLANDI</text>
        <text x="724" y="110" text-anchor="middle" fill="#64748B" font-size="10">1RM + MET Kalori Hesaplandı</text>

        <line x1="817" y1="96" x2="900" y2="96" stroke="#7C3AED" stroke-width="2" marker-end="url(#stA)"/>
        <text x="858" y="86" text-anchor="middle" fill="#6D28D9" font-size="10" font-weight="700">&lt;300ms</text>

        <rect x="904" y="64" width="185" height="64" rx="14" fill="#EDE9FE" stroke="#6D28D9" stroke-width="2.2"/>
        <text x="996" y="92" text-anchor="middle" fill="#3B0764" font-size="12" font-weight="800">SENKRONİZE EDİLDİ</text>
        <text x="996" y="110" text-anchor="middle" fill="#5B21B6" font-size="10">Kalori &amp; Protein Bütçede</text>

        <line x1="1089" y1="96" x2="1124" y2="96" stroke="#6D28D9" stroke-width="2" marker-end="url(#stA)"/>
        <circle cx="1140" cy="96" r="12" fill="none" stroke="#4C1D95" stroke-width="2.5"/>
        <circle cx="1140" cy="96" r="7" fill="#4C1D95"/>
      </svg>
    </div>

    <!-- State Machine B -->
    <div style="border:1.5px solid #A7F3D0; background:#ECFDF5; border-radius:14px; padding:14px 18px;">
      <div style="font-size:13px; font-weight:800; color:#065F46; margin-bottom:6px;">(B) ILP Akıllı Alışveriş Sepeti Durum Makinesi (ShoppingList)</div>
      <svg width="100%" height="232" viewBox="0 0 1160 232">
        <defs><marker id="stB" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#059669"/></marker></defs>
        <circle cx="26" cy="96" r="11" fill="#065F46"/>
        <line x1="37" y1="96" x2="82" y2="96" stroke="#059669" stroke-width="2" marker-end="url(#stB)"/>

        <rect x="86" y="64" width="160" height="64" rx="14" fill="#FFF" stroke="#059669" stroke-width="2"/>
        <text x="166" y="92" text-anchor="middle" fill="#065F46" font-size="12" font-weight="800">TASLAK (MENÜ)</text>
        <text x="166" y="110" text-anchor="middle" fill="#64748B" font-size="10">Haftalık Malzeme Toplamı</text>

        <line x1="246" y1="96" x2="322" y2="96" stroke="#059669" stroke-width="2" marker-end="url(#stB)"/>
        <text x="284" y="86" text-anchor="middle" fill="#047857" font-size="10" font-weight="700">kilerDüş()</text>

        <rect x="326" y="64" width="180" height="64" rx="14" fill="#FFF" stroke="#0891B2" stroke-width="2"/>
        <text x="416" y="92" text-anchor="middle" fill="#155E75" font-size="12" font-weight="800">ILP ÇÖZÜLÜYOR</text>
        <text x="416" y="110" text-anchor="middle" fill="#64748B" font-size="10">OR-Tools CBC + Bütçe Kısıtı</text>

        <!-- Branch Optimal -->
        <line x1="506" y1="84" x2="624" y2="62" stroke="#059669" stroke-width="2" marker-end="url(#stB)"/>
        <text x="565" y="60" text-anchor="middle" fill="#047857" font-size="10" font-weight="700">[Optimal]</text>
        <rect x="628" y="28" width="205" height="58" rx="14" fill="#D1FAE5" stroke="#059669" stroke-width="2.2"/>
        <text x="730" y="54" text-anchor="middle" fill="#065F46" font-size="11.5" font-weight="800">OPTİMİZE EDİLDİ</text>
        <text x="730" y="71" text-anchor="middle" fill="#047857" font-size="10">%100 Bütçe + %100 Protein</text>

        <!-- Branch Relaxed -->
        <line x1="506" y1="110" x2="624" y2="152" stroke="#D97706" stroke-width="2" marker-end="url(#stB)"/>
        <text x="560" y="148" text-anchor="middle" fill="#B45309" font-size="10" font-weight="700">[Infeasible]</text>
        <rect x="628" y="128" width="205" height="60" rx="14" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>
        <text x="730" y="154" text-anchor="middle" fill="#92400E" font-size="11.5" font-weight="800">GEVŞETİLMİŞ KISIT</text>
        <text x="730" y="172" text-anchor="middle" fill="#B45309" font-size="10">Risk R3 B Planı (%10 Esneme)</text>

        <!-- Merge to Confirmed -> Completed -->
        <path d="M 833,57 L 896,90" fill="none" stroke="#059669" stroke-width="2" marker-end="url(#stB)"/>
        <path d="M 833,158 L 896,112" fill="none" stroke="#D97706" stroke-width="2" marker-end="url(#stB)"/>

        <rect x="900" y="64" width="185" height="64" rx="14" fill="#FFF" stroke="#6D28D9" stroke-width="2"/>
        <text x="992" y="92" text-anchor="middle" fill="#4C1D95" font-size="12" font-weight="800">SATIN ALINDI</text>
        <text x="992" y="110" text-anchor="middle" fill="#64748B" font-size="10">Kiler Envanterine Aktar</text>

        <line x1="1085" y1="96" x2="1124" y2="96" stroke="#6D28D9" stroke-width="2" marker-end="url(#stB)"/>
        <circle cx="1140" cy="96" r="12" fill="none" stroke="#065F46" stroke-width="2.5"/>
        <circle cx="1140" cy="96" r="7" fill="#065F46"/>
      </svg>
    </div>
  </div>
</div>
"""

# ==============================================================================
# 11. UML COMPONENT DİYAGRAMI + VERİ AKIŞ DİYAGRAMI (DFD LEVEL 1)
# ==============================================================================
d11 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 11 — UML Bileşen (Component) ve Veri Akış Diyagramı (DFD Level 1)</div>
      <div class="diag-sub">Yazılım bileşenlerinin arayüz bağımlılıkları (üst) ve sistem içi süreç–veri deposu akışı (alt)</div>
    </div>
    <div class="diag-tag">UML Component &amp; DFD Level 1</div>
  </div>
  <div style="display:grid; grid-template-columns:1fr; gap:16px; flex:1;">
    <!-- Component Diagram -->
    <div style="border:1.5px solid #DDD6FE; background:#FAF5FF; border-radius:14px; padding:12px 18px;">
      <div style="font-size:12.5px; font-weight:800; color:#4C1D95; margin-bottom:4px;">(A) UML Bileşen (Component) Diyagramı</div>
      <svg width="100%" height="238" viewBox="0 0 1160 238">
        <defs><marker id="cArr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6" fill="none" stroke="#6D28D9" stroke-width="1.5"/></marker></defs>
        <!-- React SPA -->
        <rect x="20" y="55" width="210" height="120" rx="12" fill="#FFF" stroke="#7C3AED" stroke-width="2"/>
        <text x="125" y="82" text-anchor="middle" fill="#6D28D9" font-size="10" font-weight="700">&lt;&lt;component&gt;&gt;</text>
        <text x="125" y="102" text-anchor="middle" fill="#1E1B4B" font-size="13" font-weight="800">React Web SPA</text>
        <text x="125" y="124" text-anchor="middle" fill="#64748B" font-size="10.5">TypeScript + Tailwind</text>
        <text x="125" y="142" text-anchor="middle" fill="#64748B" font-size="10.5">Axios JWT Interceptor</text>
        <text x="125" y="160" text-anchor="middle" fill="#7C3AED" font-size="10" font-weight="700">Port: 3000 (Nginx)</text>

        <!-- Spring Boot Core -->
        <rect x="330" y="18" width="445" height="204" rx="12" fill="#FFF" stroke="#0F172A" stroke-width="2"/>
        <text x="552" y="42" text-anchor="middle" fill="#475569" font-size="10" font-weight="700">&lt;&lt;component&gt;&gt; Java Spring Boot 3.x API (Port: 8080)</text>

        <rect x="350" y="58" width="190" height="64" rx="9" fill="#F5F3FF" stroke="#8B5CF6"/>
        <text x="445" y="84" text-anchor="middle" fill="#4C1D95" font-size="11.5" font-weight="800">Auth &amp; Metabolic Mod.</text>
        <text x="445" y="104" text-anchor="middle" fill="#64748B" font-size="10">JWT • BMR • ClosedLoop</text>

        <rect x="565" y="58" width="190" height="64" rx="9" fill="#FDF2F8" stroke="#DB2777"/>
        <text x="660" y="84" text-anchor="middle" fill="#9D174D" font-size="11.5" font-weight="800">GymFit &amp; 1RM Mod.</text>
        <text x="660" y="104" text-anchor="middle" fill="#64748B" font-size="10">Split • Brzycki • İkame</text>

        <rect x="350" y="138" width="190" height="64" rx="9" fill="#ECFEFF" stroke="#0891B2"/>
        <text x="445" y="164" text-anchor="middle" fill="#155E75" font-size="11.5" font-weight="800">Spring AI RAG &amp; NLP</text>
        <text x="445" y="184" text-anchor="middle" fill="#64748B" font-size="10">MiniLM • Guard • NER</text>

        <rect x="565" y="138" width="190" height="64" rx="9" fill="#ECFDF5" stroke="#059669"/>
        <text x="660" y="164" text-anchor="middle" fill="#065F46" font-size="11.5" font-weight="800">OR-Tools ILP Mod.</text>
        <text x="660" y="184" text-anchor="middle" fill="#64748B" font-size="10">CBC Solver • Relaxed</text>

        <!-- Data Components -->
        <rect x="885" y="20" width="250" height="58" rx="10" fill="#F1F5F9" stroke="#334155" stroke-width="1.8"/>
        <text x="1010" y="46" text-anchor="middle" fill="#0F172A" font-size="12" font-weight="800">&lt;&lt;database&gt;&gt; SQLite</text>
        <text x="1010" y="64" text-anchor="middle" fill="#475569" font-size="10">JDBC • nexusfit.db</text>

        <rect x="885" y="92" width="250" height="58" rx="10" fill="#F5F3FF" stroke="#7C3AED" stroke-width="1.8"/>
        <text x="1010" y="118" text-anchor="middle" fill="#4C1D95" font-size="12" font-weight="800">&lt;&lt;vectorstore&gt;&gt; ChromaDB</text>
        <text x="1010" y="136" text-anchor="middle" fill="#6D28D9" font-size="10">HTTP :8000 • HNSW Cosine</text>

        <rect x="885" y="164" width="250" height="58" rx="10" fill="#ECFDF5" stroke="#059669" stroke-width="1.8"/>
        <text x="1010" y="190" text-anchor="middle" fill="#065F46" font-size="12" font-weight="800">&lt;&lt;external&gt;&gt; Open Food Facts</text>
        <text x="1010" y="208" text-anchor="middle" fill="#047857" font-size="10">HTTPS REST • Ürün/Alerjen</text>

        <!-- Interfaces -->
        <line x1="230" y1="115" x2="326" y2="115" stroke="#6D28D9" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#cArr)"/>
        <text x="278" y="106" text-anchor="middle" fill="#4C1D95" font-size="10" font-weight="700">REST/JSON</text>

        <line x1="775" y1="55" x2="882" y2="50" stroke="#334155" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#cArr)"/>
        <text x="830" y="45" text-anchor="middle" fill="#334155" font-size="9.5" font-weight="700">JPA/JDBC</text>

        <line x1="775" y1="120" x2="882" y2="120" stroke="#7C3AED" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#cArr)"/>
        <text x="830" y="112" text-anchor="middle" fill="#6D28D9" font-size="9.5" font-weight="700">Vector API</text>

        <line x1="775" y1="185" x2="882" y2="192" stroke="#059669" stroke-width="1.8" stroke-dasharray="5,3" marker-end="url(#cArr)"/>
        <text x="830" y="180" text-anchor="middle" fill="#047857" font-size="9.5" font-weight="700">HTTPS</text>
      </svg>
    </div>

    <!-- DFD Level 1 -->
    <div style="border:1.5px solid #CBD5E1; background:#F8FAFC; border-radius:14px; padding:12px 18px;">
      <div style="font-size:12.5px; font-weight:800; color:#0F172A; margin-bottom:4px;">(B) Veri Akış Diyagramı (DFD — Level 1)</div>
      <svg width="100%" height="260" viewBox="0 0 1160 260">
        <defs><marker id="dArr" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#475569"/></marker></defs>

        <!-- External Entity -->
        <rect x="16" y="92" width="118" height="68" fill="#4C1D95" stroke="#3B0764" stroke-width="2"/>
        <text x="75" y="122" text-anchor="middle" fill="#FFF" font-size="12" font-weight="800">KULLANICI</text>
        <text x="75" y="140" text-anchor="middle" fill="#DDD6FE" font-size="10">(Dış Varlık)</text>

        <!-- Processes P1..P5 -->
        <g text-anchor="middle" font-weight="700">
          <rect x="200" y="18" width="175" height="58" rx="22" fill="#EDE9FE" stroke="#7C3AED" stroke-width="1.8"/>
          <text x="287" y="44" fill="#4C1D95" font-size="11.5">P1: Profil &amp; BMR</text>
          <text x="287" y="61" fill="#6D28D9" font-size="9.5">Alerjen &amp; Hedef Hesabı</text>

          <rect x="200" y="98" width="175" height="58" rx="22" fill="#FCE7F3" stroke="#DB2777" stroke-width="1.8"/>
          <text x="287" y="124" fill="#9D174D" font-size="11.5">P2: Antrenman &amp; 1RM</text>
          <text x="287" y="141" fill="#BE185D" font-size="9.5">MET Yakım + İkame</text>

          <rect x="200" y="178" width="175" height="58" rx="22" fill="#CFFAFE" stroke="#0891B2" stroke-width="1.8"/>
          <text x="287" y="204" fill="#155E75" font-size="11.5">P3: NLP Öğün &amp; Sup.</text>
          <text x="287" y="221" fill="#0E7490" font-size="9.5">NER + Kreatin (+500ml)</text>

          <rect x="520" y="48" width="205" height="64" rx="22" fill="#E0E7FF" stroke="#4F46E5" stroke-width="2"/>
          <text x="622" y="76" fill="#312E81" font-size="11.5">P4: Kapalı Çevrim &amp; RAG</text>
          <text x="622" y="94" fill="#4338CA" font-size="9.5">Dinamik Kota + Güvenli Tarif</text>

          <rect x="520" y="150" width="205" height="64" rx="22" fill="#D1FAE5" stroke="#059669" stroke-width="2"/>
          <text x="622" y="178" fill="#065F46" font-size="11.5">P5: OR-Tools ILP Sepet</text>
          <text x="622" y="196" fill="#047857" font-size="9.5">Kiler Düşümü + Maliyet Min.</text>
        </g>

        <!-- Data Stores D1..D4 (Open-ended rectangles) -->
        <g font-size="11" font-weight="700" fill="#0F172A">
          <path d="M 1140,22 L 890,22 L 890,62 L 1140,62" fill="#FFF" stroke="#334155" stroke-width="1.8"/>
          <text x="904" y="46">D1 | SQLite Profil &amp; Loglar</text>

          <path d="M 1140,82 L 890,82 L 890,122 L 1140,122" fill="#FFF" stroke="#7C3AED" stroke-width="1.8"/>
          <text x="904" y="106" fill="#4C1D95">D2 | ChromaDB Tarif Vektörleri</text>

          <path d="M 1140,142 L 890,142 L 890,182 L 1140,182" fill="#FFF" stroke="#0891B2" stroke-width="1.8"/>
          <text x="904" y="166" fill="#155E75">D3 | SQLite Kiler &amp; Egzersizler</text>

          <path d="M 1140,202 L 890,202 L 890,242 L 1140,242" fill="#FFF" stroke="#059669" stroke-width="1.8"/>
          <text x="904" y="226" fill="#065F46">D4 | Open Food Facts &amp; Sepet</text>
        </g>

        <!-- Flows -->
        <g stroke="#475569" stroke-width="1.6" fill="none" marker-end="url(#dArr)">
          <path d="M 134,105 L 196,48"/>
          <path d="M 134,126 L 196,126"/>
          <path d="M 134,146 L 196,204"/>
          <path d="M 375,47 L 516,74"/>
          <path d="M 375,126 L 516,86"/>
          <path d="M 375,204 L 516,102"/>
          <path d="M 622,112 L 622,146"/>
          <path d="M 725,64 L 886,44"/>
          <path d="M 725,84 L 886,102"/>
          <path d="M 725,172 L 886,162"/>
          <path d="M 725,194 L 886,220"/>
        </g>
        <g font-size="9.5" fill="#475569" font-weight="600">
          <text x="444" y="54">BMR/Alerjen</text>
          <text x="444" y="114">+kcal / +P</text>
          <text x="444" y="176">Öğün / +500ml</text>
          <text x="630" y="135">Eksik Malzemeler</text>
          <text x="795" y="45">Log Kayıt</text>
          <text x="795" y="96">Vektör Sorgu</text>
          <text x="795" y="158">Kiler Stok</text>
          <text x="795" y="216">Optimize Sepet</text>
        </g>
      </svg>
    </div>
  </div>
</div>
"""

# ==============================================================================
# 12. PROJE YÖNETİMİ GANTT ŞEMASI (GÜZ + BAHAR — 28 HAFTA + KİLOMETRE TAŞLARI)
# ==============================================================================
tasks = [
    ("WP1: Problem Tanımı, Literatür & Vize Raporu", "Elif Kavak", "Tamamlandı", 1, 5, "#6D28D9"),
    ("WP2: Veri Toplama, Temizleme (Null/Aykırı) & Alerjen", "Elif Kavak", "Tamamlandı", 4, 9, "#7C3AED"),
    ("WP3: Gereksinim Analizi, UML/ER & UI Mockup Tasarımı", "Elif Kavak", "Tamamlandı", 8, 12, "#8B5CF6"),
    ("WP4: Test, DevOps Planlama, Final Raporu & Sunum", "Elif Kavak", "Devam Ediyor", 11, 14, "#A855F7"),
    ("WP5: Spring Boot 3.x API, JWT & SQLite Şema Kurulumu", "Elif Kavak", "Planlandı", 15, 18, "#DB2777"),
    ("WP6: GymFit 1RM, Split & Akıllı İkame + Kapalı Çevrim", "Elif Kavak", "Planlandı", 17, 20, "#EC4899"),
    ("WP7: Spring AI (ChromaDB RAG, NER) & OR-Tools ILP", "Elif Kavak", "Planlandı", 19, 23, "#0891B2"),
    ("WP8: React 18 SPA Geliştirme & API Entegrasyonu", "Elif Kavak", "Planlandı", 21, 25, "#0284C7"),
    ("WP9: Docker Compose, GitHub Actions CI/CD & DevSecOps", "Elif Kavak", "Planlandı", 24, 26, "#059669"),
    ("WP10: Benchmarking, Hata Analizi, Uçtan Uca Test & Teslim", "Elif Kavak", "Planlandı", 25, 28, "#047857"),
]

gantt_rows = ""
for idx, (title, owner, status, s_w, e_w, col) in enumerate(tasks):
    y = 78 + idx * 46
    x1 = 440 + (s_w - 1) * 26.5
    bw = (e_w - s_w + 1) * 26.5
    st_col = "#059669" if status == "Tamamlandı" else ("#D97706" if status == "Devam Ediyor" else "#64748B")
    bg_row = "#FAF5FF" if idx % 2 == 0 else "#FFFFFF"
    gantt_rows += f"""
      <rect x="14" y="{y-14}" width="1178" height="44" fill="{bg_row}"/>
      <text x="24" y="{y+12}" fill="#0F172A" font-size="11.2" font-weight="700">{title}</text>
      <text x="372" y="{y+12}" text-anchor="middle" fill="{st_col}" font-size="10" font-weight="800">{status}</text>
      <rect x="{x1:.1f}" y="{y-4}" width="{bw:.1f}" height="24" rx="7" fill="{col}"/>
      <text x="{x1+bw/2:.1f}" y="{y+12}" text-anchor="middle" fill="#FFF" font-size="10" font-weight="700">H{s_w}–H{e_w}</text>
    """

week_cols = ""
for w in range(1, 29):
    wx = 440 + (w - 1) * 26.5
    week_cols += f'<line x1="{wx:.1f}" y1="56" x2="{wx:.1f}" y2="540" stroke="#E2E8F0" stroke-width="1"/>'
    lbl = f"G{w}" if w <= 14 else f"B{w-14}"
    week_cols += f'<text x="{wx+13:.1f}" y="50" text-anchor="middle" fill="#64748B" font-size="9.2" font-weight="700">{lbl}</text>'

d12 = f"""
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 12 — Proje Yönetimi Gantt Şeması ve Kilometre Taşları (Güz + Bahar, 28 Hafta)</div>
      <div class="diag-sub">Agile / Scrum 2 haftalık sprint planı — G1–G14 (Güz Analiz/Tasarım) ve B1–B14 (Bahar Geliştirme/Test)</div>
    </div>
    <div class="diag-tag">Proje Yönetimi • 28 Haftalık Takvim</div>
  </div>
  <svg width="100%" height="615" viewBox="0 0 1208 615">
    <!-- Phase headers -->
    <rect x="440" y="8" width="371" height="24" rx="6" fill="#4C1D95"/>
    <text x="625" y="24" text-anchor="middle" fill="#FFF" font-size="11" font-weight="800">GÜZ DÖNEMİ (Eyl–Ara 2026 | Analiz &amp; Tasarım)</text>
    <rect x="814" y="8" width="372" height="24" rx="6" fill="#0F172A"/>
    <text x="1000" y="24" text-anchor="middle" fill="#FFF" font-size="11" font-weight="800">BAHAR DÖNEMİ (Şub–May 2027 | Geliştirme &amp; Test)</text>

    <text x="24" y="50" fill="#4C1D95" font-size="11" font-weight="800">İŞ PAKETİ (WORK PACKAGE)</text>
    <text x="372" y="50" text-anchor="middle" fill="#4C1D95" font-size="11" font-weight="800">DURUM</text>

    {week_cols}
    {gantt_rows}

    <!-- Term Divider -->
    <line x1="811" y1="34" x2="811" y2="546" stroke="#DC2626" stroke-width="2.2" stroke-dasharray="6,4"/>

    <!-- Milestones Strip -->
    <rect x="14" y="556" width="1178" height="48" rx="10" fill="#F5F3FF" stroke="#C4B5FD" stroke-width="1.5"/>
    <text x="28" y="584" fill="#4C1D95" font-size="11.5" font-weight="800">◆ KİLOMETRE TAŞLARI:</text>
    <g font-size="10.5" font-weight="700" fill="#1E1B4B">
      <text x="190" y="584">◆ M1: Vize (05 Kas ✓)</text>
      <text x="342" y="584">◆ M2: Veri Temizliği (G9 ✓)</text>
      <text x="515" y="584" fill="#7C3AED">◆ M3: Güz Final (27 Ara)</text>
      <text x="678" y="584">◆ M4: Core API MVP (B4)</text>
      <text x="844" y="584">◆ M5: AI &amp; ILP Entegrasyon (B9)</text>
      <text x="1032" y="584" fill="#047857">◆ M6: Nihai Teslim (B14)</text>
    </g>
  </svg>
</div>
"""

# ==============================================================================
# 13. DEVOPS & DEVSECOPS CI/CD PIPELINE DİYAGRAMI
# ==============================================================================
d13 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 13 — DevOps &amp; DevSecOps CI/CD Otomasyon Hattı (Pipeline) Diyagramı</div>
      <div class="diag-sub">GitHub Actions, Maven/Vitest Testleri, SonarQube/Trivy Güvenlik Taraması, Docker Compose, Minikube ve İzleme</div>
    </div>
    <div class="diag-tag">DevOps Planlaması • CI/CD &amp; İzleme</div>
  </div>
  <svg width="100%" height="600" viewBox="0 0 1208 600">
    <defs><marker id="dpA" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#7C3AED"/></marker></defs>

    <!-- Row 1: CI + DevSecOps -->
    <g>
      <!-- Step 1: Git -->
      <rect x="18" y="34" width="172" height="175" rx="14" fill="#F8FAFC" stroke="#334155" stroke-width="2"/>
      <rect x="18" y="34" width="172" height="32" rx="14" fill="#0F172A"/><rect x="18" y="52" width="172" height="14" fill="#0F172A"/>
      <text x="104" y="55" text-anchor="middle" fill="#FFF" font-size="11.5" font-weight="800">1. Kaynak Kod (SCM)</text>
      <text x="104" y="92" text-anchor="middle" fill="#0F172A" font-size="12.5" font-weight="800">Git &amp; GitHub</text>
      <text x="104" y="114" text-anchor="middle" fill="#475569" font-size="10.5">Branch: main / dev</text>
      <text x="104" y="132" text-anchor="middle" fill="#475569" font-size="10.5">Pull Request Tetikleyici</text>
      <text x="104" y="156" text-anchor="middle" fill="#6D28D9" font-size="10" font-weight="700">Dependabot Uyarıları</text>
      <text x="104" y="182" text-anchor="middle" fill="#64748B" font-size="9.5" class="mono">git push origin dev</text>

      <line x1="190" y1="120" x2="228" y2="120" stroke="#7C3AED" stroke-width="2.5" marker-end="url(#dpA)"/>

      <!-- Step 2: CI Build & Test -->
      <rect x="234" y="34" width="215" height="175" rx="14" fill="#FAF5FF" stroke="#7C3AED" stroke-width="2"/>
      <rect x="234" y="34" width="215" height="32" rx="14" fill="#6D28D9"/><rect x="234" y="52" width="215" height="14" fill="#6D28D9"/>
      <text x="341" y="55" text-anchor="middle" fill="#FFF" font-size="11.5" font-weight="800">2. CI Derleme &amp; Test</text>
      <text x="341" y="90" text-anchor="middle" fill="#4C1D95" font-size="12.5" font-weight="800">GitHub Actions</text>
      <text x="341" y="114" text-anchor="middle" fill="#334155" font-size="10.5">• Backend: mvn clean verify</text>
      <text x="341" y="132" text-anchor="middle" fill="#334155" font-size="10.5">• Unit/Int: JUnit 5 + Mockito</text>
      <text x="341" y="150" text-anchor="middle" fill="#334155" font-size="10.5">• Frontend: npm test (Vitest)</text>
      <text x="341" y="170" text-anchor="middle" fill="#059669" font-size="10.5" font-weight="700">• Kod Kapsamı ≥ %80 (JaCoCo)</text>
      <text x="341" y="192" text-anchor="middle" fill="#64748B" font-size="9.5" class="mono">.github/workflows/ci.yml</text>

      <line x1="449" y1="120" x2="487" y2="120" stroke="#7C3AED" stroke-width="2.5" marker-end="url(#dpA)"/>

      <!-- Step 3: DevSecOps -->
      <rect x="493" y="34" width="215" height="175" rx="14" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
      <rect x="493" y="34" width="215" height="32" rx="14" fill="#B91C1C"/><rect x="493" y="52" width="215" height="14" fill="#B91C1C"/>
      <text x="600" y="55" text-anchor="middle" fill="#FFF" font-size="11.5" font-weight="800">3. DevSecOps Güvenlik</text>
      <text x="600" y="90" text-anchor="middle" fill="#991B1B" font-size="12.5" font-weight="800">SonarQube + Trivy</text>
      <text x="600" y="114" text-anchor="middle" fill="#334155" font-size="10.5">• SAST Statik Kod Analizi</text>
      <text x="600" y="132" text-anchor="middle" fill="#334155" font-size="10.5">• OWASP Dependency-Check</text>
      <text x="600" y="150" text-anchor="middle" fill="#334155" font-size="10.5">• Trivy Docker Zafiyet Tarama</text>
      <text x="600" y="170" text-anchor="middle" fill="#DC2626" font-size="10.5" font-weight="700">• Kritik CVE = Build Durdur</text>
      <text x="600" y="192" text-anchor="middle" fill="#64748B" font-size="9.5">Secret Scanning Aktif</text>

      <line x1="708" y1="120" x2="746" y2="120" stroke="#7C3AED" stroke-width="2.5" marker-end="url(#dpA)"/>

      <!-- Step 4: Containerization -->
      <rect x="752" y="34" width="205" height="175" rx="14" fill="#ECFEFF" stroke="#0891B2" stroke-width="2"/>
      <rect x="752" y="34" width="205" height="32" rx="14" fill="#0E7490"/><rect x="752" y="52" width="205" height="14" fill="#0E7490"/>
      <text x="854" y="55" text-anchor="middle" fill="#FFF" font-size="11.5" font-weight="800">4. Paketleme (Docker)</text>
      <text x="854" y="90" text-anchor="middle" fill="#155E75" font-size="12.5" font-weight="800">Multi-Stage Docker</text>
      <text x="854" y="114" text-anchor="middle" fill="#334155" font-size="10.5">• nexusfit-api (JDK21 Alpine)</text>
      <text x="854" y="132" text-anchor="middle" fill="#334155" font-size="10.5">• nexusfit-web (Nginx+React)</text>
      <text x="854" y="150" text-anchor="middle" fill="#334155" font-size="10.5">• chromadb:latest</text>
      <text x="854" y="172" text-anchor="middle" fill="#0E7490" font-size="10.5" font-weight="700">GHCR Registry Push</text>
      <text x="854" y="192" text-anchor="middle" fill="#64748B" font-size="9.5" class="mono">docker-compose.yml</text>

      <line x1="957" y1="120" x2="995" y2="120" stroke="#7C3AED" stroke-width="2.5" marker-end="url(#dpA)"/>

      <!-- Step 5: CD Deployment -->
      <rect x="1001" y="34" width="188" height="175" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
      <rect x="1001" y="34" width="188" height="32" rx="14" fill="#047857"/><rect x="1001" y="52" width="188" height="14" fill="#047857"/>
      <text x="1095" y="55" text-anchor="middle" fill="#FFF" font-size="11.5" font-weight="800">5. CD &amp; Orkestrasyon</text>
      <text x="1095" y="90" text-anchor="middle" fill="#065F46" font-size="12.5" font-weight="800">Compose / Minikube</text>
      <text x="1095" y="114" text-anchor="middle" fill="#334155" font-size="10.5">• Yerel: Docker Compose</text>
      <text x="1095" y="132" text-anchor="middle" fill="#334155" font-size="10.5">• Ölçek: Minikube (K8s)</text>
      <text x="1095" y="150" text-anchor="middle" fill="#334155" font-size="10.5">• Rolling Update &amp; Health</text>
      <text x="1095" y="172" text-anchor="middle" fill="#059669" font-size="10.5" font-weight="700">Smoke Test (Newman)</text>
      <text x="1095" y="192" text-anchor="middle" fill="#64748B" font-size="9.5">/actuator/health → UP</text>
    </g>

    <!-- Down Arrow to Runtime & Observability -->
    <path d="M 1095,209 L 1095,274" stroke="#059669" stroke-width="2.5" marker-end="url(#dpA)"/>

    <!-- Row 2: Runtime Container Topology & Monitoring/Logging -->
    <rect x="18" y="280" width="600" height="288" rx="16" fill="#F8FAFC" stroke="#334155" stroke-width="1.8"/>
    <text x="40" y="310" fill="#0F172A" font-size="13.5" font-weight="800">🐳 Docker Compose Çalışma Ortamı (Standartlaştırılmış Container Ağı)</text>

    <rect x="40" y="330" width="168" height="118" rx="12" fill="#FFF" stroke="#7C3AED" stroke-width="1.6"/>
    <text x="124" y="356" text-anchor="middle" fill="#4C1D95" font-size="12" font-weight="800">frontend-react</text>
    <text x="124" y="378" text-anchor="middle" fill="#475569" font-size="10.5">Nginx Reverse Proxy</text>
    <text x="124" y="396" text-anchor="middle" fill="#475569" font-size="10.5">Port 3000 → 80</text>
    <text x="124" y="424" text-anchor="middle" fill="#7C3AED" font-size="10" font-weight="700">React 18 Static Build</text>

    <rect x="234" y="330" width="178" height="118" rx="12" fill="#FFF" stroke="#DB2777" stroke-width="1.6"/>
    <text x="323" y="356" text-anchor="middle" fill="#9D174D" font-size="12" font-weight="800">backend-springboot</text>
    <text x="323" y="378" text-anchor="middle" fill="#475569" font-size="10.5">Java 21 + Spring AI</text>
    <text x="323" y="396" text-anchor="middle" fill="#475569" font-size="10.5">OR-Tools + SQLite Vol.</text>
    <text x="323" y="424" text-anchor="middle" fill="#BE185D" font-size="10" font-weight="700">Port 8080 • Actuator</text>

    <rect x="438" y="330" width="158" height="118" rx="12" fill="#FFF" stroke="#0891B2" stroke-width="1.6"/>
    <text x="517" y="356" text-anchor="middle" fill="#155E75" font-size="12" font-weight="800">vector-chromadb</text>
    <text x="517" y="378" text-anchor="middle" fill="#475569" font-size="10.5">ChromaDB Server</text>
    <text x="517" y="396" text-anchor="middle" fill="#475569" font-size="10.5">Persistent Volume</text>
    <text x="517" y="424" text-anchor="middle" fill="#0E7490" font-size="10" font-weight="700">Port 8000 (Internal)</text>

    <rect x="40" y="468" width="556" height="80" rx="12" fill="#EDE9FE" stroke="#8B5CF6"/>
    <text x="60" y="494" fill="#4C1D95" font-size="12" font-weight="800">Kalıcı Depolama Birimleri (Docker Volumes) &amp; K8s Geçişi</text>
    <text x="60" y="516" fill="#334155" font-size="11">• <tspan class="mono">sqlite_data:/app/data</tspan> (İlişkisel veri kalıcılığı) &nbsp;|&nbsp; <tspan class="mono">chroma_data:/chroma/chroma</tspan> (Embedding kalıcılığı)</text>
    <text x="60" y="535" fill="#475569" font-size="10.5">• Artan trafikte Minikube/Kubernetes Deployment + Readiness/Liveness Probes ile yatay ölçekleme hazır.</text>

    <!-- Monitoring & Logging Box -->
    <rect x="646" y="280" width="543" height="288" rx="16" fill="#FAF5FF" stroke="#7C3AED" stroke-width="1.8"/>
    <text x="668" y="310" fill="#4C1D95" font-size="13.5" font-weight="800">📡 İzleme, Metrik ve Merkezi Loglama (Observability)</text>

    <rect x="668" y="330" width="242" height="145" rx="12" fill="#FFF" stroke="#8B5CF6" stroke-width="1.5"/>
    <text x="684" y="356" fill="#4C1D95" font-size="12" font-weight="800">Prometheus + Grafana</text>
    <text x="684" y="380" fill="#334155" font-size="10.8">• /actuator/prometheus scrape</text>
    <text x="684" y="400" fill="#334155" font-size="10.8">• HTTP yanıt süresi (p95 &lt;300ms)</text>
    <text x="684" y="420" fill="#334155" font-size="10.8">• JVM Bellek / CPU / Hata oranı</text>
    <text x="684" y="440" fill="#334155" font-size="10.8">• ILP &amp; RAG özel zamanlayıcılar</text>
    <text x="684" y="462" fill="#7C3AED" font-size="10" font-weight="700">Eşik Aşımı Alarm Kuralları</text>

    <rect x="926" y="330" width="242" height="145" rx="12" fill="#FFF" stroke="#059669" stroke-width="1.5"/>
    <text x="942" y="356" fill="#065F46" font-size="12" font-weight="800">ELK Stack / JSON Logging</text>
    <text x="942" y="380" fill="#334155" font-size="10.8">• Logback Yapısal JSON Çıktı</text>
    <text x="942" y="400" fill="#334155" font-size="10.8">• Trace-ID ile İstek Takibi</text>
    <text x="942" y="420" fill="#334155" font-size="10.8">• 4xx / 5xx Hata &amp; Alerjen Logu</text>
    <text x="942" y="440" fill="#334155" font-size="10.8">• Hassas Veri Maskeleme (KVKK)</text>
    <text x="942" y="462" fill="#059669" font-size="10" font-weight="700">Kibana Hata Analiz Panosu</text>

    <rect x="668" y="492" width="500" height="56" rx="12" fill="#0F172A"/>
    <text x="918" y="516" text-anchor="middle" fill="#C4B5FD" font-size="11.5" font-weight="800">Geri Bildirim Döngüsü (Continuous Feedback)</text>
    <text x="918" y="536" text-anchor="middle" fill="#E2E8F0" font-size="10.5">Canlı hata ve performans bulguları otomatik GitHub Issues kaydına dönüştürülür → Sprint Backlog</text>
  </svg>
</div>
"""

# ==============================================================================
# 14. FRONT-END EKRAN GEÇİŞ AKIŞ DİYAGRAMI (REACT ROUTER NAVIGATION FLOW)
# ==============================================================================
d14 = """
<div class="diag-wrap">
  <div class="diag-header">
    <div>
      <div class="diag-title">Şekil 14 — Front-End Ekran Geçiş Akış Diyagramı (React Router v6 SPA)</div>
      <div class="diag-sub">Kullanıcının kimlik doğrulama sonrası 6 ana ekran arasındaki gezinme ve veri senkronizasyon bağlantıları</div>
    </div>
    <div class="diag-tag">Front-End Tasarımı • Navigation Flow</div>
  </div>
  <svg width="100%" height="520" viewBox="0 0 1208 520">
    <defs><marker id="nfA" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#7C3AED"/></marker></defs>

    <!-- Node 1: Login / Onboarding -->
    <rect x="24" y="185" width="218" height="145" rx="16" fill="#0F172A" stroke="#8B5CF6" stroke-width="2.5"/>
    <text x="133" y="216" text-anchor="middle" fill="#C4B5FD" font-size="11" font-weight="800">EKRAN 1 • /onboarding</text>
    <text x="133" y="242" text-anchor="middle" fill="#FFF" font-size="14" font-weight="800">Giriş &amp; Biyometrik</text>
    <text x="133" y="261" text-anchor="middle" fill="#FFF" font-size="14" font-weight="800">Alerjen Kurulumu</text>
    <text x="133" y="288" text-anchor="middle" fill="#94A3B8" font-size="10.5">JWT Auth • BMR/TDEE</text>
    <text x="133" y="306" text-anchor="middle" fill="#34D399" font-size="10.5" font-weight="700">Alerjen Kalkanı Seçimi</text>

    <line x1="242" y1="257" x2="318" y2="257" stroke="#7C3AED" stroke-width="2.6" marker-end="url(#nfA)"/>
    <text x="280" y="246" text-anchor="middle" fill="#6D28D9" font-size="10" font-weight="700">JWT OK</text>

    <!-- Node 2: Dashboard Hub -->
    <rect x="324" y="165" width="256" height="185" rx="18" fill="#4C1D95" stroke="#A855F7" stroke-width="3"/>
    <text x="452" y="198" text-anchor="middle" fill="#DDD6FE" font-size="11" font-weight="800">EKRAN 2 • /dashboard (MERKEZ)</text>
    <text x="452" y="226" text-anchor="middle" fill="#FFF" font-size="16" font-weight="800">Biyometrik Kokpit</text>
    <text x="452" y="254" text-anchor="middle" fill="#E9D5FF" font-size="11">• Kapalı Çevrim Kalori &amp; Protein</text>
    <text x="452" y="274" text-anchor="middle" fill="#E9D5FF" font-size="11">• Hidrasyon (+500ml Kreatin)</text>
    <text x="452" y="294" text-anchor="middle" fill="#E9D5FF" font-size="11">• Doğal Dil (NLP) Hızlı Öğün</text>
    <text x="452" y="324" text-anchor="middle" fill="#67E8F9" font-size="10.5" font-weight="700">Tüm Modüller Buraya Senkronize Olur</text>

    <!-- Branching arrows to 4 module screens -->
    <path d="M 580,196 L 690,82" fill="none" stroke="#DB2777" stroke-width="2.4" marker-end="url(#nfA)"/>
    <path d="M 580,234 L 690,202" fill="none" stroke="#0891B2" stroke-width="2.4" marker-end="url(#nfA)"/>
    <path d="M 580,280 L 690,326" fill="none" stroke="#059669" stroke-width="2.4" marker-end="url(#nfA)"/>
    <path d="M 580,318 L 690,444" fill="none" stroke="#7C3AED" stroke-width="2.4" marker-end="url(#nfA)"/>

    <!-- Screen 3: GymFit -->
    <rect x="696" y="22" width="290" height="106" rx="14" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
    <text x="716" y="48" fill="#BE185D" font-size="10.5" font-weight="800">EKRAN 3 • /gymfit/studio</text>
    <text x="716" y="72" fill="#0F172A" font-size="14" font-weight="800">GymFit Studio &amp; 1RM</text>
    <text x="716" y="94" fill="#475569" font-size="11">Split Planı • Brzycki 1RM • Alet Dolu İkame</text>
    <text x="716" y="114" fill="#DB2777" font-size="10.5" font-weight="700">↺ Antrenman Bitir → Kokpite +kcal / +Protein</text>

    <!-- Screen 4: Pantry RAG -->
    <rect x="696" y="146" width="290" height="106" rx="14" fill="#ECFEFF" stroke="#0891B2" stroke-width="2"/>
    <text x="716" y="172" fill="#0E7490" font-size="10.5" font-weight="800">EKRAN 4 • /pantry/rag-recipes</text>
    <text x="716" y="196" fill="#0F172A" font-size="14" font-weight="800">Akıllı Mutfak (ChromaDB RAG)</text>
    <text x="716" y="218" fill="#475569" font-size="11">Kiler Envanteri • %0 Alerjen Güvenli Tarifler</text>
    <text x="716" y="238" fill="#0891B2" font-size="10.5" font-weight="700">→ Tek Tıkla Eksikleri ILP Sepetine Aktar</text>

    <!-- Screen 5: ILP Cart -->
    <rect x="696" y="270" width="290" height="106" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
    <text x="716" y="296" fill="#047857" font-size="10.5" font-weight="800">EKRAN 5 • /shopping/ilp-optimizer</text>
    <text x="716" y="320" fill="#0F172A" font-size="14" font-weight="800">ILP Optimize Pazar Sepeti</text>
    <text x="716" y="342" fill="#475569" font-size="11">OR-Tools Bütçe Tavanı • Kiler Düşümü</text>
    <text x="716" y="362" fill="#059669" font-size="10.5" font-weight="700">↺ Satın Alındı → Kiler Envanterini Güncelle</text>

    <!-- Screen 6: Supplements -->
    <rect x="696" y="394" width="290" height="106" rx="14" fill="#FAF5FF" stroke="#7C3AED" stroke-width="2"/>
    <text x="716" y="420" fill="#6D28D9" font-size="10.5" font-weight="800">EKRAN 6 • /supplements/analytics</text>
    <text x="716" y="444" fill="#0F172A" font-size="14" font-weight="800">Supplement &amp; Haftalık Analitik</text>
    <text x="716" y="466" fill="#475569" font-size="11">Whey • Kreatin (+500ml Su) • 7 Günlük Grafik</text>
    <text x="716" y="486" fill="#7C3AED" font-size="10.5" font-weight="700">↺ Kreatin/Whey → Kokpit Protein &amp; Su Halkası</text>

    <!-- Cross-screen loop between Screen 4 and Screen 5 -->
    <path d="M 986,200 L 1068,200 L 1068,318 L 990,318" fill="none" stroke="#059669" stroke-width="2.2" marker-end="url(#nfA)"/>
    <text x="1128" y="255" text-anchor="middle" fill="#047857" font-size="10.5" font-weight="800">Eksik</text>
    <text x="1128" y="270" text-anchor="middle" fill="#047857" font-size="10.5" font-weight="800">Malzeme</text>
    <text x="1128" y="285" text-anchor="middle" fill="#047857" font-size="10.5" font-weight="800">Akışı</text>
  </svg>
</div>
"""

render_html("diag_08_sequence_rag_ilp", d08, 1320, 770)
render_html("diag_09_activity_nlp_meal", d09, 1320, 710)
render_html("diag_10_state_diagram", d10, 1320, 710)
render_html("diag_11_component_dfd", d11, 1320, 760)
render_html("diag_12_gantt_chart", d12, 1320, 740)
render_html("diag_13_devops_pipeline", d13, 1320, 730)
render_html("diag_14_ui_navigation_flow", d14, 1320, 650)
