"""
BLG403 - Uygulama Projesi (Güz Dönemi Final)
20-30 Sayfalık Profesyonel Analiz ve Tasarım Raporu PDF Üreticisi
HTML5 + Print CSS (@page A4) -> Headless Chrome PDF
"""

import os
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASE_DIR = os.path.abspath(".")
OUT_DIR = os.path.join(BASE_DIR, "deliverables")
os.makedirs(OUT_DIR, exist_ok=True)


def img_uri(rel_path):
    p = os.path.abspath(rel_path).replace("\\", "/")
    return f"file:///{p}"


REPORT_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

@page {
  size: A4;
  margin: 17mm 15mm 18mm 15mm;
  @top-left {
    content: "BLG403 Uygulama Projesi — Güz Dönemi Analiz ve Tasarım Raporu";
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 8pt; color: #64748B;
  }
  @top-right {
    content: "MOVA";
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 8pt; font-weight: 700; color: #6D28D9;
  }
  @bottom-left {
    content: "Elif Kavak (231201024) • İstanbul Rumeli Üniversitesi";
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 8pt; color: #64748B;
  }
  @bottom-right {
    content: "Sayfa " counter(page) " / " counter(pages);
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 8.5pt; font-weight: 700; color: #4C1D95;
  }
}
@page :first {
  margin: 14mm 15mm 14mm 15mm;
  @top-left { content: none; } @top-right { content: none; }
  @bottom-left { content: none; } @bottom-right { content: none; }
}

* { box-sizing: border-box; }
body {
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  font-size: 9.6pt;
  line-height: 1.56;
  color: #1E293B;
  margin: 0; padding: 0;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

/* Cover Page */
.cover-page {
  height: 266mm;
  display: flex; flex-direction: column; justify-content: space-between;
  border: 2px solid #EDE9FE;
  border-radius: 16px;
  padding: 20mm 16mm;
  background: linear-gradient(180deg, #FAF5FF 0%, #FFFFFF 36%, #FFFFFF 82%, #F5F3FF 100%);
  page-break-after: always;
}
.cover-top { text-align: center; }
.uni-emblem {
  width: 78px; height: 78px; border-radius: 20px; margin: 0 auto 14px;
  background: linear-gradient(135deg, #4C1D95 0%, #7C3AED 55%, #C026D3 100%);
  color: #FFF; font-size: 32pt; font-weight: 800;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 10px 26px rgba(109, 40, 217, 0.28);
}
.uni-name { font-size: 13pt; font-weight: 800; color: #3B0764; letter-spacing: 0.6px; }
.fac-name { font-size: 10.5pt; font-weight: 600; color: #475569; margin-top: 3px; }
.report-type-pill {
  display: inline-block; margin-top: 18px;
  background: #4C1D95; color: #FFF; font-size: 9.5pt; font-weight: 700;
  padding: 6px 18px; border-radius: 999px; letter-spacing: 0.8px;
}
.cover-center { text-align: center; padding: 14mm 0; border-top: 2px solid #EDE9FE; border-bottom: 2px solid #EDE9FE; }
.project-brand { font-size: 12pt; font-weight: 800; color: #7C3AED; letter-spacing: 2px; margin-bottom: 8px; }
.project-title { font-size: 20pt; font-weight: 800; color: #0F172A; line-height: 1.28; margin: 0 0 10px; }
.project-subtitle { font-size: 10.5pt; color: #475569; font-weight: 500; }
.stack-pills { display: flex; flex-wrap: wrap; justify-content: center; gap: 7px; margin-top: 16px; }
.sp {
  background: #F5F3FF; color: #5B21B6; border: 1px solid #DDD6FE;
  padding: 4px 11px; border-radius: 999px; font-size: 8.4pt; font-weight: 700;
}
.meta-box {
  background: #FFFFFF; border: 1.5px solid #DDD6FE; border-radius: 12px; padding: 14px 18px;
}
.meta-table { width: 100%; border-collapse: collapse; margin: 0; }
.meta-table td { border: none; padding: 5px 8px; font-size: 9.5pt; }
.meta-table td:first-child { width: 38%; font-weight: 700; color: #4C1D95; }
.meta-table td:last-child { color: #0F172A; font-weight: 600; }

/* Headings */
h1 {
  font-size: 15.5pt; font-weight: 800; color: #3B0764;
  border-bottom: 2.5px solid #7C3AED; padding-bottom: 5px;
  margin: 0 0 11px 0; page-break-after: avoid;
}
h1 .sec-num {
  display: inline-block; background: #4C1D95; color: #FFF;
  padding: 2px 9px; border-radius: 6px; font-size: 12pt; margin-right: 8px;
  vertical-align: middle;
}
h2 {
  font-size: 11.6pt; font-weight: 800; color: #4C1D95;
  margin: 14px 0 6px 0; page-break-after: avoid;
}
h3 {
  font-size: 10.2pt; font-weight: 700; color: #0F172A;
  margin: 10px 0 4px 0; page-break-after: avoid;
}
p { margin: 0 0 8px 0; text-align: justify; }
ul, ol { margin: 4px 0 9px 0; padding-left: 18px; }
li { margin-bottom: 3.5px; }

.page-break { page-break-before: always; }

/* Callout Boxes */
.callout {
  background: #FAF5FF; border-left: 4px solid #7C3AED; border-radius: 0 10px 10px 0;
  padding: 10px 14px; margin: 10px 0; break-inside: avoid;
}
.callout-green {
  background: #ECFDF5; border-left: 4px solid #059669; border-radius: 0 10px 10px 0;
  padding: 10px 14px; margin: 10px 0; break-inside: avoid;
}
.callout-amber {
  background: #FFFBEB; border-left: 4px solid #D97706; border-radius: 0 10px 10px 0;
  padding: 10px 14px; margin: 10px 0; break-inside: avoid;
}
.callout-title { font-weight: 800; color: #3B0764; font-size: 9.5pt; margin-bottom: 4px; }

/* Tables */
table.data-table {
  width: 100%; border-collapse: collapse; margin: 8px 0 12px 0;
  font-size: 8.3pt; line-height: 1.42;
}
table.data-table th {
  background: #4C1D95; color: #FFFFFF; font-weight: 700; text-align: left;
  padding: 6.5px 7px; border: 1px solid #4C1D95;
}
table.data-table td {
  padding: 5.5px 7px; border: 1px solid #E2E8F0; vertical-align: top;
}
table.data-table tr:nth-child(even) td { background: #FAF5FF; }
table.data-table tr { break-inside: avoid; }
.tbl-caption {
  font-size: 8.8pt; font-weight: 700; color: #4C1D95;
  margin: 10px 0 4px 0; page-break-after: avoid;
}

/* Badges inside tables */
.b {
  display: inline-block; padding: 1.5px 6px; border-radius: 999px;
  font-size: 7.4pt; font-weight: 700; white-space: nowrap;
}
.b-hi { background: #FCE7F3; color: #9D174D; border: 1px solid #FBCFE8; }
.b-med { background: #FEF3C7; color: #92400E; border: 1px solid #FDE68A; }
.b-lo { background: #E0F2FE; color: #075985; border: 1px solid #BAE6FD; }
.b-ok { background: #D1FAE5; color: #065F46; border: 1px solid #A7F3D0; }
.b-v { background: #EDE9FE; color: #5B21B6; border: 1px solid #DDD6FE; }
.b-get { background: #DBEAFE; color: #1E40AF; }
.b-post { background: #D1FAE5; color: #065F46; }
.b-put { background: #FEF3C7; color: #92400E; }
.b-del { background: #FEE2E2; color: #991B1B; }

code, .mono {
  font-family: 'JetBrains Mono', monospace; font-size: 8pt;
  background: #F1F5F9; color: #4C1D95; padding: 1px 4px; border-radius: 4px;
}

/* Figures */
.figure-block {
  margin: 10px 0 13px 0; text-align: center; break-inside: avoid;
}
.figure-block img {
  max-width: 100%; height: auto;
  border: 1px solid #E2E8F0; border-radius: 10px;
  box-shadow: 0 3px 10px rgba(15, 23, 42, 0.06);
}
.figure-block.ui-fig img {
  border: 2px solid #26262E;
  box-shadow: 0 6px 18px rgba(11, 11, 13, 0.18);
}
.fig-caption {
  font-size: 8.5pt; color: #475569; margin-top: 5px; font-weight: 600;
}
.fig-caption b { color: #3B0764; }

/* TOC */
.toc-list { list-style: none; padding: 0; margin: 2px 0; }
.toc-item {
  display: flex; justify-content: space-between; padding: 2px 8px;
  border-bottom: 1px dotted #CBD5E1; font-size: 8.4pt; line-height: 1.22;
}
.toc-item.lvl1 { font-weight: 800; color: #3B0764; background: #FAF5FF; border-radius: 4px; margin-top: 2px; border-bottom: none; font-size: 8.7pt; }
.toc-item.lvl2 { padding-left: 18px; color: #334155; font-size: 8.1pt; }

/* Two column helper for compact grids */
.two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; break-inside: avoid; }
.kpi-card {
  background: #FAF5FF; border: 1px solid #DDD6FE; border-radius: 10px; padding: 10px 12px;
}
.kpi-val { font-size: 16pt; font-weight: 800; color: #4C1D95; }
.kpi-lbl { font-size: 8.2pt; color: #64748B; font-weight: 600; }

/* References */
.ref-item {
  padding-left: 22px; text-indent: -22px; margin-bottom: 4.2px;
  font-size: 8.3pt; line-height: 1.40; text-align: left;
}
"""


def fig(path, caption, ui=False, max_h=None):
    cls = "figure-block ui-fig" if ui else "figure-block"
    style = f' style="max-height:{max_h}; width:auto;"' if max_h else ""
    return f"""
    <div class="{cls}">
      <img src="{img_uri(path)}"{style} alt="{caption}"/>
      <div class="fig-caption">{caption}</div>
    </div>"""


html_content = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<title>BLG403 Güz Dönemi Final Analiz ve Tasarım Raporu — Elif Kavak</title>
<style>{REPORT_CSS}</style>
</head>
<body>

<!-- ======================================================================= -->
<!-- 1. KAPAK SAYFASI                                                        -->
<!-- ======================================================================= -->
<section class="cover-page">
  <div class="cover-top">
    <div class="uni-emblem">M</div>
    <div class="uni-name">T.C. İSTANBUL RUMELİ ÜNİVERSİTESİ</div>
    <div class="fac-name">MÜHENDİSLİK VE DOĞA BİLİMLERİ FAKÜLTESİ • BİLGİSAYAR MÜHENDİSLİĞİ BÖLÜMÜ</div>
    <div class="report-type-pill">BLG403 UYGULAMA PROJESİ — GÜZ DÖNEMİ FİNAL ANALİZ VE TASARIM RAPORU</div>
  </div>

  <div class="cover-center">
    <div class="project-brand">MOVA</div>
    <h1 class="project-title" style="border:none; text-align:center;">Yapay Zekâ Tabanlı Kişiselleştirilmiş Beslenme,<br>Egzersiz ve Akıllı Alışveriş Asistanı</h1>
    <div class="project-subtitle">Personalized AI-Driven Nutrition, Progressive Overload Workout &amp; Budget-Constrained Smart Shopping Decision Support System</div>
    <div class="stack-pills">
      <span class="sp">Java 21 • Spring Boot 3.x</span>
      <span class="sp">React 18 • TypeScript</span>
      <span class="sp">SQLite • ChromaDB</span>
      <span class="sp">Spring AI (RAG &amp; NER)</span>
      <span class="sp">Google OR-Tools (ILP)</span>
      <span class="sp">Docker • GitHub Actions</span>
    </div>
  </div>

  <div class="meta-box">
    <table class="meta-table">
      <tr><td>Öğrenci Adı – Soyadı</td><td>Elif Kavak</td></tr>
      <tr><td>Öğrenci Numarası</td><td>231201024</td></tr>
      <tr><td>Bölüm / Program</td><td>Bilgisayar Mühendisliği</td></tr>
      <tr><td>Ders ve Dönem Bilgisi</td><td>BLG403 Uygulama Projesi — 2026–2027 Güz Dönemi (Final)</td></tr>
      <tr><td>Danışman Öğretim Üyesi</td><td>Asst. Prof. Dr. Somaiyeh Dehghan</td></tr>
      <tr><td>GitHub Deposu</td><td><span class="mono">https://github.com/eceelifk/akillibeslenmsporasistan-.git</span></td></tr>
      <tr><td>Teslim Tarihi</td><td>27 Aralık 2026</td></tr>
    </table>
  </div>
</section>

<!-- ======================================================================= -->
<!-- 2. İÇİNDEKİLER                                                          -->
<!-- ======================================================================= -->
<section>
  <h1><span class="sec-num">2</span>İçindekiler</h1>
  <ul class="toc-list">
    <li class="toc-item lvl1"><span>1. Kapak Sayfası</span><span>1</span></li>
    <li class="toc-item lvl1"><span>2. İçindekiler</span><span>2</span></li>
    <li class="toc-item lvl1"><span>3. Giriş</span><span>3</span></li>
    <li class="toc-item lvl2"><span>3.1. Problem Tanımı, Arka Plan ve Motivasyon</span><span>3</span></li>
    <li class="toc-item lvl2"><span>3.2. Projenin Amacı ve Vize–Final Mimari Uyum Revizyonu</span><span>3</span></li>
    <li class="toc-item lvl2"><span>3.3. Proje Kapsamı (Kapsam Dahili ve Kapsam Dışı Unsurlar)</span><span>4</span></li>
    <li class="toc-item lvl2"><span>3.4. Raporun Yapısı</span><span>4</span></li>

    <li class="toc-item lvl1"><span>4. Gereksinim Analizi</span><span>5</span></li>
    <li class="toc-item lvl2"><span>4.1. Hedef Kullanıcılar, Paydaşlar ve Roller</span><span>5</span></li>
    <li class="toc-item lvl2"><span>4.2. Kullanıcı Hikâyeleri (User Stories)</span><span>5</span></li>
    <li class="toc-item lvl2"><span>4.3. Fonksiyonel Gereksinimler Matrisi (FR-01 – FR-14)</span><span>6</span></li>
    <li class="toc-item lvl2"><span>4.4. Fonksiyonel Olmayan Gereksinimler Matrisi (NFR-01 – NFR-08)</span><span>7</span></li>
    <li class="toc-item lvl2"><span>4.5. UML Kullanım Senaryosu (Use Case) Diyagramı</span><span>7</span></li>
    <li class="toc-item lvl2"><span>4.6. Kısıtlar, Varsayımlar ve Risk Analizi (B Planı)</span><span>8</span></li>

    <li class="toc-item lvl1"><span>5. Veri Kaynakları ve Veri Yönetimi</span><span>9</span></li>
    <li class="toc-item lvl2"><span>5.1. Veri Kaynakları ve Veri Kümeleri Tanıtım Tablosu</span><span>9</span></li>
    <li class="toc-item lvl2"><span>5.2. Gerçek Örnek Veri Kayıtları ve Veri Sözlüğü</span><span>9</span></li>
    <li class="toc-item lvl2"><span>5.3. Veri Toplama, Eksik Değer Doldurma, Aykırı Değer Temizliği ve Alerjen Etiketleme</span><span>10</span></li>
    <li class="toc-item lvl2"><span>5.4. Etiketleme Süreci, Veri Bölme ve Veri Sızıntısı (Data Leakage) Önlemleri</span><span>11</span></li>
    <li class="toc-item lvl2"><span>5.5. Kişisel Veri Gizliliği (KVKK), Güvenlik ve Lisans Koşulları</span><span>12</span></li>

    <li class="toc-item lvl1"><span>6. Sistem Tasarımı</span><span>12</span></li>
    <li class="toc-item lvl2"><span>6.1. Genel Sistem Mimarisi ve Katmanlı Mimari Gerekçesi</span><span>12</span></li>
    <li class="toc-item lvl2"><span>6.2. Java Spring Boot Katman ve Paket Yapısı</span><span>13</span></li>
    <li class="toc-item lvl2"><span>6.3. Front-End Tasarımı (React 18 SPA, Ekran Geçiş Akışı ve 6 UI Mockup)</span><span>14</span></li>
    <li class="toc-item lvl2"><span>6.4. Back-End REST API Tasarım Tablosu (22 Uç Nokta)</span><span>18</span></li>
    <li class="toc-item lvl2"><span>6.5. Veritabanı Tasarımı ve ER Diyagramı (12 SQLite Tablosu)</span><span>19</span></li>
    <li class="toc-item lvl2"><span>6.6. UML Diyagramları (Class, Sequence, Activity, State, Component) ve DFD</span><span>20</span></li>
    <li class="toc-item lvl2"><span>6.7. Harici Servis ve Kimlik Doğrulama Entegrasyonları</span><span>23</span></li>

    <li class="toc-item lvl1"><span>7. Test ve Değerlendirme Planı</span><span>24</span></li>
    <li class="toc-item lvl2"><span>7.1. Doğrulama (Verification) ve Geçerleme (Validation) Yaklaşımı</span><span>24</span></li>
    <li class="toc-item lvl2"><span>7.2. Test Türleri, Ortamı, Test Verisi ve Hata Takibi</span><span>24</span></li>
    <li class="toc-item lvl2"><span>7.3. Test Senaryoları Tablosu (20 Pozitif ve Negatif Senaryo)</span><span>25</span></li>
    <li class="toc-item lvl2"><span>7.4. Değerlendirme Metrikleri, Kıyaslama (Benchmarking) ve Kabul Ölçütleri</span><span>26</span></li>

    <li class="toc-item lvl1"><span>8. Proje Yönetimi</span><span>27</span></li>
    <li class="toc-item lvl2"><span>8.1. İş Paketleri, Görev Dağılımı, Kilometre Taşları ve Sürüm Kontrolü</span><span>27</span></li>
    <li class="toc-item lvl2"><span>8.2. Proje Yönetimi Gantt Şeması (28 Hafta)</span><span>28</span></li>

    <li class="toc-item lvl1"><span>9. DevOps Planlaması</span><span>28</span></li>
    <li class="toc-item lvl2"><span>9.1. CI/CD, Containerization, Orkestrasyon, İzleme ve DevSecOps Yaklaşımı</span><span>28</span></li>
    <li class="toc-item lvl2"><span>9.2. DevOps Pipeline Diyagramı ve Araç Seçimi Gerekçeleri</span><span>29</span></li>

    <li class="toc-item lvl1"><span>10. Sonuç ve Kaynakça</span><span>30</span></li>
  </ul>

  <div class="callout" style="margin-top:8px; padding:8px 12px; font-size:8.6pt;">
    <div class="callout-title">Şekiller ve Teknik Çıktılar Özeti</div>
    Bu rapor toplam <b>20 adet yüksek çözünürlüklü şekil</b> (14 teknik/UML/ER/Gantt/DevOps diyagramı + 6 ana ekrana ait 7 olgun mor–mat karbon ticari React UI mockup görünümü) ve <b>15 yapılandırılmış mühendislik tablosu</b> içermektedir. Tüm veri istatistikleri proje deposundaki gerçek veri setleri üzerinde çalıştırılan <code>scripts/preprocess_datasets.py</code> betiğinin doğrulanmış çıktılarıdır.
  </div>
</section>

<!-- ======================================================================= -->
<!-- 3. GİRİŞ                                                                -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">3</span>Giriş</h1>

  <h2>3.1. Problem Tanımı, Arka Plan ve Motivasyon</h2>
  <p>Günümüz kent yaşamında masa başı çalışma düzeninin yaygınlaşması ve fiziksel hareketliliğin azalması; obezite, kas kaybı ve metabolik rahatsızlıkları tetiklemektedir. Sağlıklı yaşama adım atmak, form tutmak veya kas kütlesi kazanmak isteyen bireyler dijital sağlık uygulamalarına yönelse de piyasadaki çözümler (ör. MyFitnessPal, Fitbod, Mealime) antrenman takibi, kalori yönetimi ve mutfak alışverişi süreçlerini birbirinden tamamen kopuk sistemler olarak ele almaktadır (Ramesh vd., 2023). Bu kopukluk üç somut gerçek dünya problemine yol açmaktadır:</p>
  <ol>
    <li><b>Antrenman Eforu ile Besin Tüketimi Arasındaki Kopukluk:</b> Spor salonunda ağır bir bacak veya itiş antrenmanında harcanan 450–600 kcal aktif enerji ve oluşan kas hasarı, akşam tüketilmesi gereken kalori ve protein hedefine dinamik olarak yansıtılamamaktadır. Her gün aynı sabit kalori kotasının dayatılması; ağır spor günlerinde yetersiz toparlanmaya, dinlenme günlerinde ise hedeften sapmaya yol açmaktadır (Ramesh vd., 2023).</li>
    <li><b>Plansız Antrenman, Ekipman Kısıtı ve Gelişimin Durması:</b> Yüksek kişisel antrenör maliyetleri nedeniyle bireylerin büyük kısmı plansız çalışmakta, ağırlık ve hacim artışını (<i>Progresif Aşırı Yükleme</i>) ve maksimal kaldırılabilir gücü (<i>1RM</i>) matematiksel olarak takip edememektedir (Kumar &amp; Singh, 2023). Salonda hedeflenen aletin dolu olması veya evde ekipman eksikliği durumunda bilimsel olarak aynı kas lifini hedefleyen eşdeğer egzersiz seçilememektedir.</li>
    <li><b>Mutfak Envanterinin Değerlendirilememesi, Alerjen Riski ve Bütçe Baskısı:</b> Bireyler buzdolabındaki mevcut malzemeleri planlayamadıkları için gıda israfına uğramakta veya dışarıdan yüksek maliyetli hazır gıdalara yönelmektedir. Sağlık kısıtı/alerjisi olan bireylerde standart öneri sistemleri güvenlik riski doğurabilmekte (Wickramasinghe &amp; Fernando, 2022), manuel gramaj girişi ise kullanıcı terk oranını artırmaktadır (Gupta vd., 2023). Mevcut kileri düşerek yalnızca eksik ürünleri bütçe tavanı altında optimize eden bütünleşik bir sepet mekanizması bulunmamaktadır (Alvarez &amp; Martinez, 2022).</li>
  </ol>

  <h2>3.2. Projenin Amacı ve Vize–Final Mimari Uyum Revizyonu</h2>
  <p>Bu projenin temel amacı; Yazılım Geliştirme Yaşam Döngüsü (SDLC) ilkeleri doğrultusunda, bireylerin <b>spor salonu antrenman performansını, kişiselleştirilmiş beslenme/takviye yönetimini, kiler envanteri tabanlı tarif önerisini ve bütçe kısıtlı akıllı alışverişini</b> tek bir kapalı çevrim karar destek sisteminde (<b>MOVA</b>) birleştirmektir. Vize raporunda belirlenen <b>9 ölçülebilir mühendislik hedefi (H-1 – H-9)</b> eksiksiz korunarak bu Güz Dönemi Final Raporunda ayrıntılı analiz, veri yönetimi, mimari, API, veritabanı, test ve DevOps tasarımına dönüştürülmüştür.</p>

  <div class="callout-amber">
    <div class="callout-title">Vize → Final Mimari Uyum Revizyonu (BLG403 Back-End Zorunluluğu)</div>
    Vize raporunda ilk prototip için Python FastAPI ve Flet öngörülmüş olmakla birlikte, BLG403 Güz Dönemi Final Rehberi'ndeki <i>"Bahar dönemindeki uygulamada back-end geliştirmesi yalnızca Java Spring Boot veya C# .NET ile yapılmalıdır"</i> zorunluluğuna %100 uyum sağlamak amacıyla sistemin ana back-end mimarisi <b>Java 21 + Spring Boot 3.x</b>, ön yüzü modern <b>React 18 + TypeScript</b> SPA olarak revize edilmiştir. Vizede taahhüt edilen tüm yapay zekâ ve yöneylem bileşenleri (ChromaDB + <code>all-MiniLM-L6-v2</code> RAG, NLP öğün ayrıştırma ve Tam Sayılı Doğrusal Programlama) başka bir back-end dili/çatısı kullanılmaksızın doğrudan Java ekosisteminde <b>Spring AI</b> ve <b>Google OR-Tools (Java CBC)</b> ile, yerel hafif veritabanı sözü ise <b>SQLite</b> ile birebir korunmuştur.
  </div>

  <h2>3.3. Proje Kapsamı (Kapsam Dahili ve Kapsam Dışı Unsurlar)</h2>
  <div class="two-col">
    <div class="callout-green" style="margin:0;">
      <div class="callout-title" style="color:#065F46;">Kapsam Dahilinde Olan Unsurlar (Vize ile %100 Tutarlı)</div>
      <ul style="font-size:8.7pt; margin:4px 0 0 0;">
        <li><b>Metabolik Profilleme (H-1):</b> Mifflin-St Jeor (1990) ile BMR, TDEE, makro/mikro hedefler ve <b>Alerjen Güvenlik Katmanı</b> (%0 ihlal).</li>
        <li><b>Kişiselleştirilmiş Antrenman Spliti &amp; İkame (H-2):</b> Seviye/ekipmana göre PPL, Upper/Lower, Full Body + alet doluysa <b>Akıllı Egzersiz İkamesi</b>.</li>
        <li><b>Progresif Aşırı Yükleme &amp; 1RM (H-3):</b> Brzycki formülüyle 1RM, haftalık hacim ve ağırlık artırma önerisi.</li>
        <li><b>Kiler + RAG Tarif Önerisi (H-4):</b> Evdeki malzemelerle ChromaDB + <code>all-MiniLM-L6-v2</code> semantik tarif eşleştirme.</li>
        <li><b>Kapalı Çevrim Kalori &amp; Protein Senkronu (H-5):</b> Antrenman MET harcaması + RPE yorgunluğunun &lt;300 ms içinde bütçeye yansıması.</li>
        <li><b>Akıllı Supplement Takipçisi (H-6):</b> Whey proteinin canlı sayaca eklenmesi; kreatin kaydında su hedefine <b>otomatik +500 ml</b> eklenmesi.</li>
        <li><b>Doğal Dil ile Hızlı Öğün Kaydı (H-7):</b> Serbest metin öğün girişinin Spring AI NER katmanıyla ayrıştırılması.</li>
        <li><b>Bütçe Kısıtlı ILP Alışveriş Sepeti (H-8):</b> Kiler düşümü sonrası Google OR-Tools (ILP) ile en ekonomik/yüksek proteinli sepet ve sıkı bütçede gevşetilmiş kısıt (B Planı).</li>
        <li><b>Hafif Yerel Altyapı &amp; DevOps (H-9):</b> SQLite + ChromaDB + Docker Compose + GitHub Actions CI/CD.</li>
      </ul>
    </div>
    <div class="callout" style="margin:0; background:#FEF2F2; border-left-color:#DC2626;">
      <div class="callout-title" style="color:#991B1B;">Kapsam Dışında Olan Unsurlar</div>
      <ul style="font-size:8.7pt; margin:4px 0 0 0;">
        <li><b>Klinik Tıbbi Tedavi ve Tanı:</b> Sistem tıbbi bir cihaz veya klinik diyetisyen yerine geçmez; sağlıklı yaşam ve spor karar destek yazılımıdır.</li>
        <li><b>Canlı Market Ödeme ve Kurye Entegrasyonu:</b> Online kredi kartı tahsilatı veya canlı market sipariş teslimatı yapılmayacaktır; ürün fiyatları açık veri setleri ve temsili TR fiyat tablosuyla modellenmektedir.</li>
        <li><b>Özel Donanım / Sensör Üretimi:</b> Akıllı saat veya biyometrik sensör donanımı üretilmeyecek; responsive web arayüzü ve yerel SQLite kayıtları kullanılacaktır.</li>
        <li><b>Güz Dönemi Kod Tamamlama Sınırı:</b> Güz döneminde analiz, veri temizliği, prototip arayüz mockupları ve tam teknik tasarım tamamlanmakta; üretime hazır Spring Boot + React uygulaması Bahar döneminde kodlanacaktır.</li>
      </ul>
    </div>
  </div>

  <h2>3.4. Raporun Yapısı</h2>
  <p>Bu rapor SDLC analiz ve tasarım aşamalarını izleyen 10 bölümden oluşmaktadır: Bölüm 4'te kullanıcılar, kullanıcı hikâyeleri, fonksiyonel/fonksiyonel olmayan gereksinim matrisleri, UML Use Case diyagramı ve risk analizi; Bölüm 5'te gerçek veri kümeleri, eksik/aykırı veri temizliği sonuçları, veri sözlüğü, veri bölme ve KVKK yaklaşımı; Bölüm 6'da Spring Boot 3.x + React 18 sistem mimarisi, 6 yüksek çözünürlüklü ekran tasarımı, 22 uç noktalı REST API tablosu, 12 tablolu SQLite ER diyagramı ve UML diyagramları; Bölüm 7'de doğrulama/geçerleme test planı, 20 test senaryosu ve kabul ölçütleri; Bölüm 8'de 28 haftalık proje yönetimi ve Gantt şeması; Bölüm 9'da CI/CD, Docker ve DevSecOps planı; Bölüm 10'da ise sonuçlar ve APA 7 kaynakça sunulmaktadır.</p>
</section>

<!-- ======================================================================= -->
<!-- 4. GEREKSİNİM ANALİZİ                                                   -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">4</span>Gereksinim Analizi</h1>

  <h2>4.1. Hedef Kullanıcılar, Paydaşlar ve Roller</h2>
  <p>Sistemin temel sorusu olan <i>"Geliştireceğimiz sistem hangi işleri yapacak ve hangi koşulları sağlayacak?"</i> sorusuna yanıt verebilmek için hedef kullanıcı profilleri ve roller aşağıdaki tabloda tanımlanmıştır.</p>

  <div class="tbl-caption">Tablo 1 — Hedef Kullanıcı Segmentleri, Sistem Rolleri ve Temel Beklentiler</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:20%;">Kullanıcı / Paydaş</th><th style="width:14%;">Sistem Rolü</th><th style="width:36%;">Profil ve İhtiyaçlar</th><th style="width:30%;">Temel Beklenti</th></tr>
    </thead>
    <tbody>
      <tr><td><b>Fitness ve Spor Yapanlar</b></td><td><code>ROLE_USER</code></td><td>Kas kazanımı, kuvvet artışı (1RM), antrenman hacmi, protein ve takviye dengesini bilimsel izlemek isteyen bireyler.</td><td>Dinamik split, 1RM grafiği, alet dolu ikamesi ve spor harcamasının beslenmeye anlık yansıması.</td></tr>
      <tr><td><b>Yoğun Çalışanlar &amp; Öğrenciler</b></td><td><code>ROLE_USER</code></td><td>Haftalık yemek planlamaya vakti sınırlı, mutfak bütçesini kontrol altında tutmak isteyen bireyler.</td><td>Tek cümleyle hızlı öğün girişi (NLP) ve bütçeyi aşmayan en ekonomik proteinli market sepeti.</td></tr>
      <tr><td><b>Kiler Değerlendirenler</b></td><td><code>ROLE_USER</code></td><td>Evdeki malzemeleri ziyan etmeden hızlı, pratik ve yerel Türk mutfağına uygun tarifler arayan tüketiciler.</td><td>Buzdolabındaki malzemelerle en yüksek örtüşen sıfır israflı tarifler ve eksik ürün aktarımı.</td></tr>
      <tr><td><b>Alerji / Özel Diyeti Olanlar</b></td><td><code>ROLE_USER</code></td><td>Laktoz, gluten, kuruyemiş, yumurta veya deniz ürünü kısıtı bulunan hassas bireyler.</td><td>%0 alerjen ihlali garantili sert ön-filtreleme (Alerjen Güvenlik Katmanı).</td></tr>
      <tr><td><b>Sistem Yöneticisi / Geliştirici</b></td><td><code>ROLE_ADMIN</code></td><td>Veri setlerini, ChromaDB embedding indeksini ve sistem sağlık metriklerini yöneten teknik paydaş.</td><td>Actuator/Prometheus izleme, otomatik CI/CD, güncel tarif/ürün veri yönetimi.</td></tr>
    </tbody>
  </table>

  <h2>4.2. Kullanıcı Hikâyeleri (User Stories)</h2>
  <div class="tbl-caption">Tablo 2 — Öncelikli Kullanıcı Hikâyeleri (US-01 – US-08)</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:8%;">ID</th><th style="width:62%;">Kullanıcı Hikâyesi (User Story)</th><th style="width:30%;">İlişkili Modül / Hedef</th></tr>
    </thead>
    <tbody>
      <tr><td><b>US-01</b></td><td><i>Bir kullanıcı olarak</i> boy, kilo, yaş, cinsiyet, hedef ve alerjenlerimi girdiğimde BMR/TDEE ve güvenli beslenme limitlerimin otomatik hesaplanmasını istiyorum.</td><td>Metabolik Profilleme (H-1)</td></tr>
      <tr><td><b>US-02</b></td><td><i>Bir sporcu olarak</i> haftalık antrenman günüme ve ekipmanıma (salon/ev) uygun bir split oluşturulmasını ve salonda alet doluysa aynı kas grubunu çalıştıran alternatif hareket önerilmesini istiyorum.</td><td>GymFit Studio &amp; İkame (H-2)</td></tr>
      <tr><td><b>US-03</b></td><td><i>Bir sporcu olarak</i> yaptığım set, tekrar ve ağırlıkları kaydettiğimde Brzycki 1RM değerimin, haftalık hacmimin ve ağırlık artırma önerisinin otomatik hesaplanmasını istiyorum.</td><td>Progresif Aşırı Yükleme (H-3)</td></tr>
      <tr><td><b>US-04</b></td><td><i>Bir kullanıcı olarak</i> antrenmanı bitirip RPE yorgunluk puanımı girdiğimde harcanan kalorinin ve toparlanma proteininin anında (&lt;300 ms) günlük beslenme kokpitime eklenmesini istiyorum.</td><td>Kapalı Çevrim Senkron (H-5)</td></tr>
      <tr><td><b>US-05</b></td><td><i>Bir kullanıcı olarak</i> evdeki malzemeleri seçtiğimde alerjenlerimi %100 hariç tutan en uygun Türk yemek tariflerinin semantik benzerlikle önerilmesini istiyorum.</td><td>Kiler &amp; ChromaDB RAG (H-4)</td></tr>
      <tr><td><b>US-06</b></td><td><i>Yoğun bir öğrenci olarak</i> "180g tavuk, 1 tabak bulgur ve 1 ölçek whey yedim" gibi tek bir cümle yazdığımda kalori ve makroların otomatik ayrıştırılıp kaydedilmesini istiyorum.</td><td>Doğal Dil Öğün Kaydı (H-7)</td></tr>
      <tr><td><b>US-07</b></td><td><i>Bir sporcu olarak</i> kreatin takviyesi kaydettiğimde günlük su hedefime otomatik +500 ml eklenmesini, whey protein kaydında ise protein sayacımın güncellenmesini istiyorum.</td><td>Akıllı Supplement (H-6)</td></tr>
      <tr><td><b>US-08</b></td><td><i>Bütçe odaklı bir kullanıcı olarak</i> haftalık menüden kilerimdeki ürünler düşüldükten sonra belirlediğim bütçe tavanını aşmadan protein hedefimi karşılayan en ucuz alışveriş listesinin üretilmesini istiyorum.</td><td>OR-Tools ILP Sepet (H-8)</td></tr>
    </tbody>
  </table>

  <h2>4.3. Fonksiyonel Gereksinimler Matrisi (FR-01 – FR-14)</h2>
  <p>Her fonksiyonel gereksinime benzersiz bir kimlik numarası, açık tanım, öncelik seviyesi ve Bahar döneminde uygulanacak doğrulama yöntemi atanmıştır.</p>

  <div class="tbl-caption">Tablo 3 — Fonksiyonel Gereksinimler Matrisi</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:9%;">ID</th><th style="width:19%;">Modül</th><th style="width:42%;">Gereksinim Açıklaması</th><th style="width:10%;">Öncelik</th><th style="width:20%;">Doğrulama Yöntemi</th></tr>
    </thead>
    <tbody>
      <tr><td><b>FR-01</b></td><td>Kimlik Doğrulama</td><td>Kullanıcı e-posta/parola ile kayıt olabilmeli, JWT Bearer token ile oturum açabilmeli ve yalnızca kendi verisine erişebilmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>MockMvc + JWT Security Integration Test</td></tr>
      <tr><td><b>FR-02</b></td><td>Metabolik Analiz</td><td>Sistem Mifflin-St Jeor (1990) denklemleriyle BMR, TDEE, günlük kalori ve hedefe (Bulk/Definasyon/Koruma) göre makro hedeflerini hesaplamalıdır.</td><td><span class="b b-hi">Yüksek</span></td><td>JUnit 5 Birim Testi (%100 formül tutarlılığı)</td></tr>
      <tr><td><b>FR-03</b></td><td>Alerjen Kalkanı</td><td>Kullanıcı alerjenlerini (gluten, laktoz, yumurta, kuruyemiş, susam, balık, soya) seçebilmeli; sistem bu alerjenleri içeren tarif ve ürünleri %100 engellemelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>JUnit 5 + Negatif API Güvenlik Testi</td></tr>
      <tr><td><b>FR-04</b></td><td>Antrenman Spliti</td><td>Sistem kullanıcının deneyim seviyesi, haftalık gün sayısı ve ekipmanına (salon/ev) göre PPL, Upper/Lower veya Full Body programı üretmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>Servis Birim Testi + Senaryo Kontrolü</td></tr>
      <tr><td><b>FR-05</b></td><td>Akıllı İkame</td><td>Kullanıcı "Alet Dolu" veya ekipman kısıtı belirttiğinde aynı <code>primaryMuscles</code> ve hareket mekaniğine sahip alternatif egzersizler puanlanarak sunulmalıdır.</td><td><span class="b b-hi">Yüksek</span></td><td>Biyomekanik Eşleşme Birim Testi</td></tr>
      <tr><td><b>FR-06</b></td><td>1RM &amp; Hacim</td><td>Sistem set, tekrar ve ağırlık kayıtlarından Brzycki formülüyle 1RM ve haftalık kas hacmini (<code>set×tekrar×kg</code>) hesaplayıp ağırlık artış önerisi üretmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>JUnit 5 Matematiksel Doğrulama</td></tr>
      <tr><td><b>FR-07</b></td><td>Kapalı Çevrim</td><td>Tamamlanan antrenmanın Ainsworth MET kalori harcaması ve RPE yorgunluk puanı, günlük kalori kotasına ve protein hedefine anlık olarak yansıtılmalıdır.</td><td><span class="b b-hi">Yüksek</span></td><td>Integration Test + Yanıt Süresi Ölçümü</td></tr>
      <tr><td><b>FR-08</b></td><td>Kiler Envanteri</td><td>Kullanıcı evdeki malzemeleri miktar/birim bilgisiyle ekleyebilmeli, güncelleyebilmeli, silebilmeli ve alışveriş sonrası stoka aktarabilmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>CRUD API Integration Test (Postman)</td></tr>
      <tr><td><b>FR-09</b></td><td>RAG Tarif Öneri</td><td>Sistem kiler malzemelerini <code>all-MiniLM-L6-v2</code> ile vektörleştirerek ChromaDB üzerinden en uyumlu, alerjen-güvenli ilk 5 tarifi ve eksik malzemelerini döndürmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>P@5 / NDCG@5 Değerlendirme Testi</td></tr>
      <tr><td><b>FR-10</b></td><td>NLP Öğün Kaydı</td><td>Serbest metinle girilen Türkçe öğün cümlesi Spring AI NER ile besin, porsiyon, kalori ve makrolara ayrıştırılarak SQLite'a kaydedilmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>Etiketli Test Kümesi (Macro-F1, MAE)</td></tr>
      <tr><td><b>FR-11</b></td><td>Akıllı Supplement</td><td>Whey/kreatin/vitamin takviyeleri kaydedilebilmeli; whey proteini günlük sayaca, kreatin alımı ise su hedefine otomatik <code>+500 ml</code> eklemelidir.</td><td><span class="b b-med">Orta</span></td><td>JUnit 5 İş Kuralı Testi + UI Testi</td></tr>
      <tr><td><b>FR-12</b></td><td>ILP Sepet Opt.</td><td>Haftalık menüden kiler düşüldükten sonra eksik ürünler Google OR-Tools (CBC) ILP ile bütçe tavanı altında minimum maliyet / maksimum protein için çözülmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>OR-Tools Optimizasyon &amp; Tasarruf Testi</td></tr>
      <tr><td><b>FR-13</b></td><td>Gevşetilmiş Kısıt</td><td>Bütçe tavanı nedeniyle ILP çözümsüz (infeasible) kaldığında sistem protein alt sınırını %10 esneterek kullanıcıya uyarı eşliğinde geçerli alternatif sepet üretmelidir.</td><td><span class="b b-med">Orta</span></td><td>Negatif Sınır Değeri Testi (Edge Case)</td></tr>
      <tr><td><b>FR-14</b></td><td>Haftalık Analitik</td><td>Sistem 7 günlük kalori dengesi, 1RM trendi, antrenman hacmi ve mutfak tasarrufunu grafiksel olarak sunmalı ve dışa aktarım desteklemelidir.</td><td><span class="b b-lo">Düşük</span></td><td>Sistem &amp; Kabul Testi (Playwright)</td></tr>
    </tbody>
  </table>

  <h2>4.4. Fonksiyonel Olmayan Gereksinimler Matrisi (NFR-01 – NFR-08)</h2>
  <p>Kalite beklentileri soyut ifadeler yerine sayısal, ölçülebilir ve test edilebilir ölçütler biçiminde tanımlanmıştır.</p>

  <div class="tbl-caption">Tablo 4 — Ölçülebilir Fonksiyonel Olmayan Gereksinimler Matrisi</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:9%;">ID</th><th style="width:16%;">Kalite Kategorisi</th><th style="width:45%;">Ölçülebilir Gereksinim Tanımı</th><th style="width:10%;">Öncelik</th><th style="width:20%;">Doğrulama Aracı</th></tr>
    </thead>
    <tbody>
      <tr><td><b>NFR-01</b></td><td>Performans (Senkron)</td><td>Kapalı çevrim kalori/protein senkronizasyonu ve standart CRUD API yanıt süresi p95 değerinde <b>≤ 300 ms</b> olmalıdır.</td><td><span class="b b-hi">Yüksek</span></td><td>Prometheus / Actuator + JMeter</td></tr>
      <tr><td><b>NFR-02</b></td><td>Performans (AI/ILP)</td><td>ChromaDB RAG tarif araması <b>≤ 1.500 ms</b>, Google OR-Tools ILP sepet çözümü <b>≤ 500 ms</b> içinde tamamlanmalıdır.</td><td><span class="b b-hi">Yüksek</span></td><td>API Zamanlayıcı &amp; Profilleme</td></tr>
      <tr><td><b>NFR-03</b></td><td>Ölçeklenebilirlik</td><td>Sistem yerel Docker ortamında en az <b>50 eşzamanlı kullanıcı</b> isteğini %1'in altında hata oranıyla karşılayabilmelidir.</td><td><span class="b b-med">Orta</span></td><td>Yük Testi (k6 / JMeter)</td></tr>
      <tr><td><b>NFR-04</b></td><td>Güvenlik &amp; Gizlilik</td><td>Parolalar <b>BCrypt (cost≥10)</b> ile özetlenmeli, tüm uç noktalar <b>JWT (HS256, 24 saat)</b> ile korunmalı, yetkisiz erişimler <code>401/403</code> döndürmelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>Spring Security Test + OWASP ZAP</td></tr>
      <tr><td><b>NFR-05</b></td><td>Güvenilirlik (Alerjen)</td><td>Alerjen Güvenlik Katmanı tüm öneri ve sepet çıktılarında <b>%0.0 sakıncalı öneri oranı</b> sağlamalıdır.</td><td><span class="b b-hi">Yüksek</span></td><td>Otomatik Regresyon &amp; Güvenlik Testi</td></tr>
      <tr><td><b>NFR-06</b></td><td>AI / ML Doğruluğu</td><td>RAG motoru <b>Precision@5 ≥ 0.80</b> ve <b>NDCG@5 ≥ 0.82</b>; NLP öğün ayrıştırıcı <b>Macro-F1 ≥ 0.85</b>, <b>MAE ≤ 45 kcal</b>; ILP sepet <b>≥ %15 tasarruf</b> hedeflemelidir.</td><td><span class="b b-hi">Yüksek</span></td><td>Python/Java Benchmark Test Paketi</td></tr>
      <tr><td><b>NFR-07</b></td><td>Kullanılabilirlik &amp; Tema</td><td>Yeni bir kullanıcı öğün kaydını <b>≤ 15 saniyede</b>, egzersiz ikamesini <b>≤ 2 tıklamada</b> tamamlayabilmeli; arayüz masaüstü/mobilde (375–1440px) bozulmamalı, <b>varsayılan Koyu (Dark)</b> tema ile açılıp tek tıkla <b>Açık (Light)</b> temaya geçebilmelidir.</td><td><span class="b b-med">Orta</span></td><td>Kullanıcı Görev Testi (SUS ≥ 80)</td></tr>
      <tr><td><b>NFR-08</b></td><td>Taşınabilirlik</td><td>Tüm sistem <code>docker compose up</code> tek komutuyla Windows, Linux ve macOS ortamlarında ek ücretli lisans gerektirmeden (0 TL) ayağa kalkabilmelidir.</td><td><span class="b b-med">Orta</span></td><td>Clean-Machine Docker Kurulum Testi</td></tr>
    </tbody>
  </table>

  <h2>4.5. UML Kullanım Senaryosu (Use Case) Diyagramı</h2>
  <p>Şekil 3, sistemin birincil aktörü olan Kullanıcı (Sporcu/Birey) ile ikincil sistem aktörleri (Spring AI &amp; ChromaDB, OR-Tools ILP &amp; Open Food Facts) arasındaki 14 kullanım senaryosunu ve zorunlu (<code>&lt;&lt;include&gt;&gt;</code>) / koşullu (<code>&lt;&lt;extend&gt;&gt;</code>) ilişkileri göstermektedir. Örneğin profil oluşturma her zaman BMR/TDEE hesabını içerirken (<code>include</code>), alet dolu olduğunda egzersiz ikamesi ve kreatin kullanımında +500 ml su güncellemesi koşullu olarak (<code>extend</code>) tetiklenir.</p>
  {fig("design/diagrams/diag_03_use_case.png", "<b>Şekil 3:</b> MOVA UML Kullanım Senaryosu (Use Case) Diyagramı (UC-01 – UC-14).", max_h="125mm")}

  <h2>4.6. Kısıtlar, Varsayımlar ve Risk Analizi (B Planı)</h2>
  <ul>
    <li><b>Teknoloji Kısıtı:</b> BLG403 yönergesi gereği back-end yalnızca Java Spring Boot ile geliştirilecektir; ücretli bulut API anahtarlarına bağımlılık yerine yerel/açık kaynak modeller (<code>all-MiniLM-L6-v2</code>, ChromaDB, OR-Tools, SQLite) tercih edilmiştir.</li>
    <li><b>Bütçe ve Zaman Kısıtı:</b> Toplam yazılım/donanım ek bütçesi <b>0 TL</b>, toplam süre Güz + Bahar <b>28 hafta</b>dır.</li>
    <li><b>Varsayımlar:</b> Kullanıcının biyometrik değerleri ve kiler girişlerini doğru girdiği; market birim fiyatlarının açık veri seti ve güncel ortalama TR piyasa tablosunu temsil ettiği varsayılır.</li>
  </ul>

  <div class="tbl-caption">Tablo 5 — Risk Analizi, Etki Değerlendirmesi ve B Planı</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:6%;">ID</th><th style="width:18%;">Risk Tanımı</th><th style="width:9%;">Olasılık</th><th style="width:9%;">Etki</th><th style="width:24%;">Olası Sonuç</th><th style="width:34%;">Önlem ve B Planı</th></tr>
    </thead>
    <tbody>
      <tr><td><b>R1</b></td><td>Veri Eksikliği ve Aykırı Değerler</td><td><span class="b b-med">Orta</span></td><td><span class="b b-hi">Yüksek</span></td><td>Hatalı pişirme süresi, porsiyon veya besin hesabı.</td><td><code>preprocess_datasets.py</code> ile Regex metin kurtarma + kategori medyanı + birim hata temizliği Güz döneminde tamamlandı.</td></tr>
      <tr><td><b>R2</b></td><td>Ağır AI / Vektör Gecikmesi</td><td><span class="b b-med">Orta</span></td><td><span class="b b-hi">Yüksek</span></td><td>Arayüz donması, &gt;1.5 sn sorgu yanıtı.</td><td>Embedding'ler ön-hesaplanmış olarak ChromaDB HNSW indeksinde tutulur; sık sorgular Spring Cache ile önbelleklenir.</td></tr>
      <tr><td><b>R3</b></td><td>ILP Optimizasyon Kilitlenmesi</td><td><span class="b b-lo">Düşük</span></td><td><span class="b b-med">Orta</span></td><td>Aşırı dar bütçede çözümsüzlük (Infeasible), boş sepet.</td><td>Otomatik <b>Gevşetilmiş Kısıt (Relaxed Constraint)</b> B Planı: protein alt sınırı %10 esnetilerek en ekonomik geçerli sepet üretilir.</td></tr>
      <tr><td><b>R4</b></td><td>SQLite Eşzamanlı Yazma Kilidi</td><td><span class="b b-med">Orta</span></td><td><span class="b b-med">Orta</span></td><td>Yüksek eşzamanlılıkta <code>SQLITE_BUSY</code> hatası.</td><td>SQLite <b>WAL (Write-Ahead Logging)</b> modu ve <code>busy_timeout=5000ms</code> etkinleştirilir; yüksek ölçekte JPA üzerinden PostgreSQL'e sıfır kod değişikliğiyle geçiş mümkündür.</td></tr>
      <tr><td><b>R5</b></td><td>NLP Porsiyon Sapması</td><td><span class="b b-med">Orta</span></td><td><span class="b b-med">Orta</span></td><td>"1 tabak" gibi muğlak ifadelerde kalori hatası.</td><td>Standart Türk porsiyon sözlüğü (1 tabak = 200g, 1 kâse = 250ml) + düşük güven skorunda kullanıcı onay/düzenleme ekranı.</td></tr>
      <tr><td><b>R6</b></td><td>Zaman ve Kapsam Aşımı</td><td><span class="b b-lo">Düşük</span></td><td><span class="b b-hi">Yüksek</span></td><td>Bahar tesliminde modül gecikmesi.</td><td>MVP önceliklendirmesi: önce çekirdek API + RAG + ILP, ardından analitik ve ek görselleştirmeler Agile sprintlerle teslim edilir.</td></tr>
    </tbody>
  </table>
</section>

<!-- ======================================================================= -->
<!-- 5. VERİ KAYNAKLARI VE VERİ YÖNETİMİ                                     -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">5</span>Veri Kaynakları ve Veri Yönetimi</h1>

  <h2>5.1. Veri Kaynakları ve Veri Kümeleri Tanıtım Tablosu</h2>
  <p>Proje, tamamı açık erişimli ve ücretsiz lisanslı dört ana veri kümesi üzerine kuruludur. Yerel Türk mutfağına özgülüğü korumak amacıyla 3.320 tariflik Türkçe veri seti birincil RAG bilgi tabanı olarak konumlandırılmış; 231.637 tariflik Food.com veri seti ise model kıyaslama ve genişletme korpusu olarak yapılandırılmıştır.</p>

  <div class="tbl-caption">Tablo 6 — Kullanılan Veri Kaynakları, Büyüklükler, Formatlar ve Erişim Koşulları</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:18%;">Veri Kümesi</th><th style="width:18%;">Kaynak &amp; Bağlantı</th><th style="width:13%;">Kayıt / Boyut</th><th style="width:11%;">Format</th><th style="width:24%;">Temel Alanlar</th><th style="width:16%;">Lisans / Erişim</th></tr>
    </thead>
    <tbody>
      <tr><td><b>Türkçe Tarif Veri Seti</b><br><code>turkish_recipes_3320.json</code></td><td>Açık Yerel Tarif Korpusu (Proje Deposu <code>data/</code>)</td><td><b>3.320</b> tarif<br>(8.4 MB)</td><td>JSON</td><td><code>tarif_adi</code>, <code>kategori</code>, <code>porsiyon</code>, <code>hazirlik/pisirme_suresi_dk</code>, <code>malzemeler</code>, <code>yapilis_adimlari</code></td><td>Açık Akademik Kullanım (Yerelde mevcut)</td></tr>
      <tr><td><b>Food.com Recipes</b><br><code>RAW_recipes.csv</code></td><td>Kaggle (Li, 2019)<br><code>kaggle.com/datasets/shuyangli94</code></td><td><b>231.637</b> tarif<br>(294.5 MB)</td><td>CSV</td><td><code>name</code>, <code>minutes</code>, <code>submitted</code> (1999–2018), <code>tags</code>, <code>nutrition[7]</code>, <code>ingredients</code>, <code>steps</code></td><td>CC0 / Açık Lisans (<code>.gitignore</code> ile yerel)</td></tr>
      <tr><td><b>Free Exercise-DB</b><br><code>exercises.json</code></td><td>GitHub Open DB<br><code>github.com/yuhonas/free-exercise-db</code></td><td><b>876</b> hareket<br>(1.0 MB)</td><td>JSON + JPG CDN</td><td><code>name</code>, <code>force</code>, <code>level</code>, <code>mechanic</code>, <code>equipment</code>, <code>primaryMuscles</code>, <code>instructions</code>, <code>images[2]</code></td><td>Unlicense / Kamu Malı (Yerelde mevcut)</td></tr>
      <tr><td><b>Open Food Facts (TR)</b></td><td>Open Food Facts API<br><code>world.openfoodfacts.org</code></td><td>~25.000+ TR ürün alt kümesi</td><td>REST JSON / CSV</td><td><code>code</code> (barkod), <code>product_name</code>, <code>nutriments_100g</code> (kcal, protein, karb, yağ), <code>allergens_tags</code></td><td>ODbL 1.0 (Ücretsiz Açık Veri)</td></tr>
    </tbody>
  </table>

  <h2>5.2. Gerçek Örnek Veri Kayıtları ve Veri Sözlüğü</h2>
  <p>Aşağıdaki tablolar, proje deposundaki gerçek veri dosyaları üzerinde <code>scripts/preprocess_datasets.py</code> çalıştırıldıktan sonra elde edilen temizlenmiş ve zenginleştirilmiş temsili kayıtları göstermektedir (kişisel veya hassas veri içermez).</p>

  <div class="tbl-caption">Tablo 7 — Temizlenmiş Türkçe Tarifler (<code>turkish_recipes_cleaned.json</code>) Gerçek Örnek Kayıtları</div>
  <table class="data-table">
    <thead>
      <tr><th>ID</th><th>Tarif Adı</th><th>Kategori</th><th>Porsiyon</th><th>Hazırlık</th><th>Pişirme</th><th>Tespit Edilen Alerjenler</th><th>Doldurulan Alanlar (Provenance)</th></tr>
    </thead>
    <tbody>
      <tr><td class="mono">TR-0001</td><td><b>Sodalı Köfte</b></td><td>ana yemek</td><td>5</td><td>40 dk</td><td>20 dk</td><td><code>gluten</code></td><td><code>porsiyon, hazirlik_suresi_dk</code></td></tr>
      <tr><td class="mono">TR-0011</td><td><b>Tavuklu Şehzade Kebabı</b></td><td>ana yemek</td><td>5</td><td>40 dk</td><td>20 dk</td><td><span class="b b-ok">Alerjensiz</span></td><td><code>porsiyon, hazirlik_suresi_dk</code></td></tr>
      <tr><td class="mono">TR-0051</td><td><b>Fırında İç Pilavlı Bütün Tavuk</b></td><td>ana yemek</td><td>5</td><td>40 dk</td><td>12 dk</td><td><code>sut_laktoz</code></td><td><code>porsiyon, pisirme, hazirlik</code></td></tr>
      <tr><td class="mono">TR-0121</td><td><b>Fırında Kıymalı Patates Dizmesi</b></td><td>ana yemek</td><td>5</td><td>40 dk</td><td>45 dk</td><td><span class="b b-ok">Alerjensiz</span></td><td><code>porsiyon, hazirlik_suresi_dk</code></td></tr>
    </tbody>
  </table>

  <div class="tbl-caption">Tablo 8 — Temizlenmiş ve MET Zenginleştirilmiş Egzersizler (<code>exercises_cleaned.json</code>) Gerçek Örnek Kayıtları</div>
  <table class="data-table">
    <thead>
      <tr><th>Egzersiz ID</th><th>Hareket Adı</th><th>Ana Kas</th><th>Ekipman</th><th>Seviye</th><th>Mekanik</th><th>Ainsworth MET</th></tr>
    </thead>
    <tbody>
      <tr><td class="mono">3_4_Sit-Up</td><td>3/4 Sit-Up</td><td>abdominals</td><td>body only</td><td>beginner</td><td>compound</td><td><b>6.0</b></td></tr>
      <tr><td class="mono">Alternating_Floor_Press</td><td>Alternating Floor Press</td><td>chest</td><td>kettlebells</td><td>beginner</td><td>compound</td><td><b>6.0</b></td></tr>
      <tr><td class="mono">Bent_Over_Dumbbell_Rear...</td><td>Bent Over Dumbbell Rear Delt Raise</td><td>shoulders</td><td>dumbbell</td><td>beginner</td><td>isolation</td><td><b>6.0</b></td></tr>
      <tr><td class="mono">Decline_EZ_Bar_Triceps...</td><td>Decline EZ Bar Triceps Extension</td><td>triceps</td><td>barbell</td><td>beginner</td><td>isolation</td><td><b>6.0</b></td></tr>
    </tbody>
  </table>

  <div class="tbl-caption">Tablo 9 — Temel Sistem Veri Sözlüğü (Data Dictionary)</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:20%;">Alan Adı</th><th style="width:13%;">Veri Tipi</th><th style="width:18%;">Kısıt / Aralık</th><th style="width:49%;">Açıklama ve Kullanım Amacı</th></tr>
    </thead>
    <tbody>
      <tr><td><code>malzeme_listesi_norm</code></td><td>TEXT[] (JSON)</td><td>NOT NULL, küçük harf</td><td>Tarif malzemelerinin birimlerden arındırılmış kanonik listesi; <code>all-MiniLM-L6-v2</code> embedding girdisi.</td></tr>
      <tr><td><code>alerjenler</code></td><td>TEXT[] (JSON)</td><td>7 standart sınıf</td><td><code>gluten, sut_laktoz, yumurta, kuruyemis, susam, balik_deniz_urunu, soya</code>; ChromaDB hard-filter alanı.</td></tr>
      <tr><td><code>imputed_fields</code></td><td>TEXT[] (JSON)</td><td>Denetim alanı</td><td>Hangi alanların ham veride eksik olup sonradan doldurulduğunu kaydeden şeffaflık/izlenebilirlik bayrağı.</td></tr>
      <tr><td><code>estimated_1rm_kg</code></td><td>REAL</td><td>&gt; 0.0</td><td>Brzycki formülü <code>W / (1.0278 - 0.0278 × R)</code> ile hesaplanan maksimal kaldırılabilir güç tahmini.</td></tr>
      <tr><td><code>rpe_fatigue</code></td><td>INTEGER</td><td>1 – 10 arası</td><td>Algılanan efor/yorgunluk puanı; yüksek yorgunlukta (RPE ≥ 8) günlük toparlanma protein bonusunu tetikler.</td></tr>
      <tr><td><code>met_value</code></td><td>REAL</td><td>2.5 – 8.0</td><td>Ainsworth vd. (2011) fiziksel aktivite katsayısı; <code>MET × 3.5 × kg / 200 × dk</code> ile kalori yakımı hesaplar.</td></tr>
      <tr><td><code>water_bonus_ml</code></td><td>INTEGER</td><td>0 veya +500</td><td>Kreatin monohidrat kaydı algılandığında günlük hidrasyon hedefine eklenen otomatik su miktarı.</td></tr>
      <tr><td><code>relaxed_mode</code></td><td>BOOLEAN</td><td>true / false</td><td>OR-Tools ILP çözücüsünün sıkı bütçe nedeniyle B Planı (%10 esneme) kullanıp kullanmadığını gösterir.</td></tr>
    </tbody>
  </table>

  <h2>5.3. Veri Toplama, Eksik Değer Doldurma, Aykırı Değer Temizliği ve Alerjen Etiketleme</h2>
  <p>Ham veri kümeleri üzerinde yapılan ilk denetimde (data audit) <code>turkish_recipes_3320.json</code> içinde <b>%98.0 oranında eksik <code>porsiyon</code></b>, <b>%89.4 eksik <code>hazirlik_suresi_dk</code></b> ve <b>%54.0 eksik <code>pisirme_suresi_dk</code></b> tespit edilmiş; ayrıca <b>3600 dakika</b> gibi saniye–dakika birim dönüşüm hatası kaynaklı <b>24 aşırı aykırı değer</b> saptanmıştır. Benzer şekilde <code>exercises.json</code> dosyasında 77 ekipman, 87 mekanik ve 30 kuvvet değeri eksik bulunmuştur. Bu sorunları bilimsel ve tekrar üretilebilir biçimde çözmek amacıyla <code>scripts/preprocess_datasets.py</code> hattı geliştirilerek çalıştırılmıştır:</p>
  <ol>
    <li><b>Aykırı Değer ve Birim Düzeltme:</b> 600–10.800 aralığında olup 60'a tam bölünen süreler (ör. 3600 sn → 60 dk) otomatik dakikaya çevrilmiş; hazırlık süresi ≤ 120 dk, pişirme süresi ≤ 180 dk üst sınırlarıyla sınırlandırılmıştır (toplam <b>24 aykırı kayıt</b> düzeltildi).</li>
    <li><b>İki Aşamalı Eksik Veri Kurtarma (Regex + Kategori Medyanı):</b> Eksik pişirme süreleri için önce <code>yapilis_adimlari</code> metninden düzenli ifadelerle (<code>(\\d+)\\s*(?:dk|dakika)</code>) gerçek süre çıkarılmış (<b>613 tarifin pişirme süresi ve 33 pişirme yöntemi doğrudan metinden kurtarıldı!</b>). Kalan eksikler; pişirme gerektirmeyen kategorilerde (salata, içecek, turşu) <code>0 dk</code>, diğerlerinde kategori bazlı medyan değerlerle doldurulmuştur.</li>
    <li><b>Deterministik Alerjen ve MET Zenginleştirme:</b> 3.320 tarifin tamamı 7 temel alerjen sınıfında etiketlenmiş (<b>Süt/Laktoz: 2.048</b>, <b>Gluten: 1.924</b>, <b>Yumurta: 1.287</b>, <b>Kuruyemiş: 570</b>, <b>Susam: 256</b>, <b>Balık: 31</b>, <b>Soya: 15</b>; <b>638 tamamen alerjensiz tarif</b>), 876 egzersizin tamamına ise Ainsworth vd. (2011) MET katsayısı atanmıştır.</li>
  </ol>

  <div class="tbl-caption">Tablo 10 — Gerçekleştirilen Veri Temizliği ve Eksik Değer Doldurma (Öncesi vs. Sonrası Sonuçları)</div>
  <table class="data-table">
    <thead>
      <tr><th>Veri Seti &amp; Alan</th><th>Ham Eksik Sayısı (%)</th><th>Aykırı Düzeltilen</th><th>Regex ile Kurtarılan</th><th>Medyan / Kural ile Doldurulan</th><th>Sonrası Eksik (%)</th></tr>
    </thead>
    <tbody>
      <tr><td>Türkçe Tarifler — <code>porsiyon</code></td><td>3.252 (%98.0)</td><td>0</td><td>0</td><td>3.252 (Kategori medyanı)</td><td><span class="b b-ok">0 (%0.0)</span></td></tr>
      <tr><td>Türkçe Tarifler — <code>hazirlik_suresi_dk</code></td><td>2.968 (%89.4)</td><td><b>15</b></td><td>0</td><td>2.968 (Kat. medyanı + karmaşıklık)</td><td><span class="b b-ok">0 (%0.0)</span></td></tr>
      <tr><td>Türkçe Tarifler — <code>pisirme_suresi_dk</code></td><td>1.794 (%54.0)</td><td><b>9</b></td><td><b>613</b></td><td>1.181 (Salata/İçecek=0, diğer medyan)</td><td><span class="b b-ok">0 (%0.0)</span></td></tr>
      <tr><td>Türkçe Tarifler — <code>pisirme_yontemi</code></td><td>253 (%7.6)</td><td>0</td><td><b>33</b></td><td>220 (Kategori kuralı)</td><td><span class="b b-ok">0 (%0.0)</span></td></tr>
      <tr><td>Exercise-DB — <code>equipment</code></td><td>77 (%8.8)</td><td>0</td><td>0</td><td>77 (<code>body only</code>)</td><td><span class="b b-ok">0 (%0.0)</span></td></tr>
      <tr><td>Exercise-DB — <code>mechanic / force / instr.</code></td><td>87 / 30 / 5</td><td>0</td><td>0</td><td>87 / 30 / 5 (Kategori kuralı)</td><td><span class="b b-ok">0 (%0.0)</span></td></tr>
    </tbody>
  </table>

  {fig("design/diagrams/diag_04_data_pipeline.png", "<b>Şekil 4:</b> Veri Toplama, Temizleme, Alerjen Etiketleme, Sızıntısız Bölme ve Vektörleştirme İş Akışı.", max_h="112mm")}

  <h2>5.4. Etiketleme Süreci, Veri Bölme ve Veri Sızıntısı (Data Leakage) Önlemleri</h2>
  <ul>
    <li><b>Etiketleme Süreci:</b> Doğal dil öğün kaydı (H-7) değerlendirmesi için 300 adet Türkçe serbest metin öğün cümlesinden oluşan altın standart (gold-standard) test korpusu <code>[BESİN_ADI, MİKTAR, BİRİM, TAKVİYE]</code> BIO etiketleme şemasıyla hazırlanacaktır. RAG değerlendirmesi için 50 farklı kiler kombinasyonunda uygun tarifler 0–3 arası alaka derecesiyle (relevance grade) puanlanacaktır; çelişkili durumlarda Türk Beslenme Rehberi (TÜBER) ve diyetetik standart porsiyon tablosu hakem ölçüt olarak kullanılacaktır.</li>
    <li><b>Veri Bölme Oranları:</b> Makine öğrenmesi ve NLP değerlendirme kümeleri <b>%70 Eğitim / %15 Doğrulama / %15 Test</b> oranıyla <b>Stratified Group Split</b> yaklaşımıyla ayrılacaktır.</li>
    <li><b>Veri Sızıntısı (Data Leakage) Önlemi:</b> Aynı yemeğin farklı yazım varyantları (ör. "tavuk sote" ve "sebzeli tavuk sote") aynı grup anahtarına atanarak hem eğitim hem test kümesine düşmesi kesin olarak engellenecektir. TF-IDF vektörleştiricisi, normalizasyon istatistikleri ve kategori medyanları yalnızca eğitim kümesinde fit edilip doğrulama/test kümelerine uygulanacaktır.</li>
  </ul>

  <h2>5.5. Kişisel Veri Gizliliği (KVKK), Güvenlik ve Lisans Koşulları</h2>
  <p>Bireyin boy, kilo, yaş, cinsiyet ve gıda alerjisi bilgileri 6698 sayılı <b>Kişisel Verilerin Korunması Kanunu (KVKK)</b> kapsamında hassas sağlık verisi niteliğindedir. Bu nedenle sistem "yerel öncelikli" (local-first) SQLite mimarisiyle tasarlanmıştır; kullanıcı verileri harici üçüncü taraf sunuculara aktarılmaz. Parolalar BCrypt ile tek yönlü özetlenir, tüm API trafiği JWT ile yetkilendirilir ve loglama katmanında kişisel tanımlayıcılar (e-posta, sağlık kısıtı) maskelenir. Tüm harici veri setleri açık lisanslıdır (CC0, Unlicense, ODbL 1.0) ve raporda kaynak gösterilmiştir.</p>
</section>

<!-- ======================================================================= -->
<!-- 6. SİSTEM TASARIMI                                                      -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">6</span>Sistem Tasarımı</h1>

  <h2>6.1. Genel Sistem Mimarisi ve Katmanlı Mimari Gerekçesi</h2>
  <p>MOVA, <b>İstemci–Sunucu (Client–Server)</b> ve <b>Çok Katmanlı Mimari (N-Tier Layered Architecture)</b> desenleri birleştirilerek tasarlanmıştır. Bu yaklaşımın tercih edilme gerekçeleri şunlardır: (1) React 18 SPA istemcisi ile Java Spring Boot 3.x sunucusunun REST/JSON üzerinden tamamen ayrıştırılması sayesinde ileride mobil (React Native/Flutter) istemci eklenmesi kolaylaşır; (2) ağır yapay zekâ (Spring AI + ChromaDB) ve yöneylem (Google OR-Tools) hesaplamaları sunucu tarafında izole edilerek istemci gecikmeleri (Risk R2) önlenir; (3) her katman (Controller, Service, Repository) bağımsız olarak JUnit 5 ve Mockito ile test edilebilir.</p>
  {fig("design/diagrams/diag_01_system_architecture.png", "<b>Şekil 1:</b> MOVA Genel Sistem Mimarisi (React 18 ↔ Java Spring Boot 3.x ↔ SQLite + ChromaDB + Open Food Facts).", max_h="98mm")}

  <h2>6.2. Java Spring Boot Katman ve Paket Yapısı</h2>
  <p>Back-end uygulaması Java 21 ve Spring Boot 3.3 üzerinde Maven proje yapısıyla kurgulanmıştır. Şekil 2'de görüldüğü gibi <code>com.mova.api</code> ana paketi; <b>Controller</b> (REST uç noktaları ve <code>@Valid</code> DTO doğrulama), <b>Service</b> (Mifflin-St Jeor, Brzycki 1RM, Akıllı İkame, Kapalı Çevrim ve Supplement iş kuralları), <b>AI &amp; Optimization</b> (<code>AllergenGuardService</code>, <code>ChromaRagRecipeService</code>, <code>NlpMealParserService</code>, <code>OrToolsIlpBasketService</code>), <b>Repository</b> (Spring Data JPA arayüzleri), <b>Entity</b> (12 SQLite varlık sınıfı), <b>Security</b> (JWT filtresi) ve <b>Exception</b> (merkezi hata yakalama) paketlerine ayrılmıştır.</p>
  {fig("design/diagrams/diag_02_springboot_layers.png", "<b>Şekil 2:</b> Java Spring Boot 3.x Katmanlı Mimari ve Maven Paket Hiyerarşisi.", max_h="96mm")}

  <div class="page-break"></div>
  <h2>6.3. Front-End Tasarımı (React 18 SPA, Ekran Geçiş Akışı, Mor Koyu/Açık Tema ve UI Mockup'ları)</h2>
  <p>Kullanıcı arayüzü, lüks atletik spor uygulamalarının (Equinox, Whoop, Alo) yüksek kontrastlı ve dokunsal (tactile) estetiğini temel alan <b>Derin Olgun Mor &amp; Mat Karbon (Deep Plum/Violet <code>#6D28D9 / #8B5CF6</code> + Matte Obsidian <code>#0B0A0F</code>)</b> tasarım sistemiyle <b>React 18 + TypeScript + Tailwind CSS</b> için tasarlanmıştır. Uygulama ilk açılışta (kullanıcı farklı bir tercih yapmadıkça) otomatik olarak <b>Koyu (Dark) Tema</b> ile başlar; sol menüdeki <b>Koyu / Açık Tema Anahtarı</b> ile tek tıkla <b>Açık (Light) Tema</b>ya (<code>#F6F5FA</code> + <code>#FFFFFF</code> + Derin Mor <code>#6D28D9</code>) geçilebilir ve tercih <code>localStorage</code> ile korunur. Tasarımda düz kutular yerine derinlikli kartlar, <b>profil fotoğrafı ile cihaz içi şifreli Önce/Sonra gelişim galerisi</b>, <b>gerçek çift kareli fotoğraflı hareket form rehberi ve program süresi ilerleme çubuğu</b>, <b>yemek fotoğraflı tarif kartları</b> ve <b>tikli günlük takviyeler + bugün kullanılmayan takviyeler</b> görünümü bir arada sunulmuştur.</p>

  {fig("design/diagrams/diag_14_ui_navigation_flow.png", "<b>Şekil 14:</b> Front-End Ekran Geçiş Akış Diyagramı (React Router v6 SPA Navigasyon Mimarisi).", max_h="96mm")}

  <p>Aşağıda uygulamanın 6 temel ekranına ait yüksek çözünürlüklü arayüz tasarımları (UI Mockup) ve her ekranın işlevsel tasarımı sunulmuştur:</p>

  {fig("design/mockups/ui_01_onboarding_profile.png", "<b>Şekil 15 (Ekran 1):</b> Profil &amp; Fiziksel Gelişim — Profil fotoğrafı, Mifflin-St Jeor hedefleri, Alerjen Kalkanı ve cihazda şifreli Önce/Sonra (Before/After) gelişim fotoğrafı galerisi.", ui=True, max_h="105mm")}

  <div class="page-break"></div>
  {fig("design/mockups/ui_02_dashboard_cockpit.png", "<b>Şekil 16a (Ekran 2 — Varsayılan Mor Koyu Tema):</b> Günlük Kokpit — Kalori/protein halkası, kreatin +500 ml su, hızlı doğal dil öğün girişi, yemek fotoğraflı akşam önerisi ve Koyu/Açık tema anahtarı.", ui=True, max_h="104mm")}

  {fig("design/mockups/ui_02_dashboard_light.png", "<b>Şekil 16b (Ekran 2 — Açık / Light Tema Modu):</b> Kullanıcının tek tıkla Açık temaya geçmesi durumunda Mova kokpitinin açık lavanta-beyaz + derin mor gündüz görünümü.", ui=True, max_h="104mm")}

  <div class="page-break"></div>
  {fig("design/mockups/ui_03_gymfit_1rm_substitute.png", "<b>Şekil 17 (Ekran 3):</b> Antrenman Ekranı — Gerçek çift kareli fotoğraflı hareket form rehberi ve yapılış adımları, Brzycki 1RM eğrisi, 12 haftalık program süresi ilerleme çubuğu ve 'Alet Dolu' ikame motoru.", ui=True, max_h="106mm")}

  {fig("design/mockups/ui_04_pantry_rag_recipes.png", "<b>Şekil 18 (Ekran 4):</b> Mutfağım &amp; Akıllı Tarifler — Gerçek yemek fotoğraflı tarif kartları, ChromaDB RAG eşleşme yüzdesi, %0 alerjen güvenlik kalkanı ve eksikleri sepete aktarım.", ui=True, max_h="106mm")}

  <div class="page-break"></div>
  {fig("design/mockups/ui_05_ilp_shopping_cart.png", "<b>Şekil 19 (Ekran 5):</b> Haftalık Alışveriş Sepeti — Kiler düşümlü liste, bütçe sınırı, %23,1 tasarruf analitiği ve esnek bütçe güvencesi.", ui=True, max_h="106mm")}

  {fig("design/mockups/ui_06_supplements_analytics.png", "<b>Şekil 20 (Ekran 6):</b> Günlük Takviyeler &amp; İlerleme — Tikli günlük takviye takibi (Kreatin +500 ml su), aynı ekranda 'Bugün Kullanılmayanlar' listesi ve 7 günlük kalori uyumu.", ui=True, max_h="104mm")}

  <h2>6.4. Back-End REST API Tasarım Tablosu (22 Uç Nokta)</h2>
  <p>Tüm API uç noktaları <code>/api/v1</code> ön eki altında RESTful standartlara uygun olarak tasarlanmıştır. <code>/auth/*</code> dışındaki tüm uç noktalar <code>Authorization: Bearer &lt;JWT&gt;</code> başlığı gerektirir. Hatalar RFC 7807 (<code>ProblemDetail</code>) standardında <code>400</code> (doğrulama), <code>401</code> (yetkisiz), <code>403</code> (yasak), <code>404</code> (bulunamadı) ve <code>422</code> (iş kuralı/kısıt hatası) kodlarıyla döndürülür.</p>

  <div class="tbl-caption">Tablo 11 — Java Spring Boot REST API Tasarım Sözleşmesi (22 Uç Nokta)</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:7%;">Metot</th><th style="width:27%;">Endpoint (<code>/api/v1/...</code>)</th><th style="width:24%;">Amaç</th><th style="width:22%;">Girdi / Parametreler</th><th style="width:20%;">Beklenen Yanıt &amp; Hatalar</th></tr>
    </thead>
    <tbody>
      <tr><td><span class="b b-post">POST</span></td><td><code>/auth/register</code></td><td>Yeni kullanıcı kaydı (BCrypt)</td><td><code>email, password, fullName</code></td><td><code>201</code> UserDTO | <code>400, 409</code></td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/auth/login</code></td><td>JWT erişim anahtarı üretimi</td><td><code>email, password</code></td><td><code>200</code> TokenDTO | <code>401</code></td></tr>
      <tr><td><span class="b b-get">GET</span></td><td><code>/profile/me</code></td><td>Profil &amp; BMR/TDEE hedefleri</td><td>JWT Header</td><td><code>200</code> ProfileDTO | <code>401</code></td></tr>
      <tr><td><span class="b b-put">PUT</span></td><td><code>/profile/biometrics</code></td><td>Boy/kilo/hedef güncelle &amp; BMR</td><td><code>weightKg, heightCm, age, goal</code></td><td><code>200</code> MetabolicDTO | <code>400</code></td></tr>
      <tr><td><span class="b b-put">PUT</span></td><td><code>/profile/allergens</code></td><td>Alerjen güvenlik kısıtlarını kaydet</td><td><code>allergenCodes[]</code></td><td><code>200</code> GuardSummary | <code>400</code></td></tr>
      <tr><td><span class="b b-get">GET</span></td><td><code>/dashboard/cockpit</code></td><td>Günlük kapalı çevrim özet</td><td><code>?date=YYYY-MM-DD</code></td><td><code>200</code> CockpitDTO | <code>401</code></td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/workouts/split/generate</code></td><td>Kişiselleştirilmiş split oluştur</td><td><code>daysPerWeek, level, equipment</code></td><td><code>201</code> SplitPlanDTO | <code>400</code></td></tr>
      <tr><td><span class="b b-get">GET</span></td><td><code>/exercises/search</code></td><td>876 egzersizde kas/ekipman arama</td><td><code>?muscle=&amp;equipment=&amp;q=</code></td><td><code>200</code> List&lt;ExerciseDTO&gt;</td></tr>
      <tr><td><span class="b b-get">GET</span></td><td><code>/exercises/{id}/substitutes</code></td><td>Alet dolu akıllı egzersiz ikamesi</td><td>Path <code>id</code>, <code>?availableEq=</code></td><td><code>200</code> Top-3 MatchDTO | <code>404</code></td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/workouts/sessions/{id}/log</code></td><td>Set/tekrar/kg kaydı + Brzycki 1RM</td><td><code>exerciseId, sets, reps, weightKg</code></td><td><code>201</code> OneRmDTO | <code>400, 404</code></td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/workouts/sessions/{id}/complete</code></td><td>Antrenmanı bitir + kapalı çevrim</td><td><code>durationMin, rpeFatigue (1-10)</code></td><td><code>200</code> SyncResultDTO (&lt;300ms)</td></tr>
      <tr><td><span class="b b-get">GET</span></td><td><code>/workouts/analytics/1rm</code></td><td>Egzersiz bazlı 1RM &amp; hacim trendi</td><td><code>?exerciseId=&amp;weeks=6</code></td><td><code>200</code> ProgressionDTO</td></tr>
      <tr><td><span class="b b-get">GET</span></td><td><code>/pantry/items</code></td><td>Kullanıcı kiler envanteri listesi</td><td>JWT Header</td><td><code>200</code> List&lt;PantryItemDTO&gt;</td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/pantry/items</code></td><td>Kilere malzeme ekle / güncelle</td><td><code>ingredientNorm, qty, unit</code></td><td><code>201</code> PantryItemDTO | <code>400</code></td></tr>
      <tr><td><span class="b b-del">DEL</span></td><td><code>/pantry/items/{id}</code></td><td>Kilerden malzeme sil</td><td>Path <code>id</code></td><td><code>204</code> No Content | <code>404</code></td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/recipes/recommend/rag</code></td><td>Alerjen-güvenli ChromaDB RAG</td><td><code>category, maxKcal, maxCookMin</code></td><td><code>200</code> Top-5 RagRecipeDTO</td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/meals/nlp</code></td><td>Doğal dil serbest metin öğün kaydı</td><td><code>rawText</code> (TR cümle)</td><td><code>201</code> ParsedMealDTO | <code>422</code></td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/supplements/log</code></td><td>Supplement kaydı (+500ml kreatin)</td><td><code>type, dosageGrams</code></td><td><code>201</code> SupplementSyncDTO</td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/hydration/log</code></td><td>Hızlı su tüketimi ekleme (+250/500)</td><td><code>amountMl</code></td><td><code>200</code> HydrationDTO | <code>400</code></td></tr>
      <tr><td><span class="b b-post">POST</span></td><td><code>/shopping/ilp/optimize</code></td><td>Kiler düşümlü OR-Tools ILP sepet</td><td><code>recipeIds[], budgetLimitTry</code></td><td><code>200</code> IlpCartDTO | <code>422</code></td></tr>
      <tr><td><span class="b b-put">PUT</span></td><td><code>/shopping/items/{id}/check</code></td><td>Ürün alındı işaretle → kilere aktar</td><td><code>checked, syncToPantry</code></td><td><code>200</code> CartItemDTO | <code>404</code></td></tr>
      <tr><td><span class="b b-get">GET</span></td><td><code>/analytics/weekly</code></td><td>7 günlük makro, hacim, tasarruf</td><td><code>?weekStart=YYYY-MM-DD</code></td><td><code>200</code> WeeklyReportDTO</td></tr>
    </tbody>
  </table>

  <div class="page-break"></div>
  <h2>6.5. Veritabanı Tasarımı ve ER Diyagramı (12 SQLite Tablosu)</h2>
  <p>İlişkisel veri katmanı Üçüncü Normal Form (3NF) ilkelerine uygun olarak <b>12 SQLite tablosu</b> biçiminde tasarlanmıştır. Tekil kullanıcı tablosu (<code>users</code>); biyometrik profile (<code>user_profiles</code>) <b>1:1</b>, alerjenlere (<code>user_allergens</code>), kiler envanterine (<code>pantry_items</code>), antrenman oturumlarına (<code>workout_sessions</code>), öğünlere (<code>meal_logs</code>), takviyelere (<code>supplement_logs</code>) ve alışveriş sepetlerine (<code>shopping_lists</code>) <b>1:N</b> ilişkilerle bağlanır. Sık sorgulanan yabancı anahtarlar (<code>user_id</code>, <code>session_id</code>, <code>logged_at</code>) B-Tree indeksleriyle hızlandırılmıştır.</p>
  {fig("design/diagrams/diag_05_er_diagram.png", "<b>Şekil 5:</b> SQLite İlişkisel Veritabanı ER (Entity–Relationship) Diyagramı (12 Tablo, PK/FK ve Kardinaliteler).", max_h="106mm")}

  <h2>6.6. UML Diyagramları ve Sistem Etkileşimleri</h2>
  <h3>6.6.1. UML Sınıf (Class) Diyagramı</h3>
  <p>Şekil 6, Spring Boot uygulamasının çekirdek <code>@Entity</code> varlık sınıfları ile <code>@Service</code> iş mantığı sınıflarını, alan veri tiplerini, temel metot imzalarını (ör. <code>calcBrzycki1Rm()</code>, <code>syncWorkoutToBudget()</code>, <code>solveCbcIlp()</code>, <code>isSafe()</code>) ve bağımlılık ilişkilerini göstermektedir.</p>
  {fig("design/diagrams/diag_06_class_diagram.png", "<b>Şekil 6:</b> UML Sınıf (Class) Diyagramı — Java Spring Boot Alan Varlıkları ve Servis Sınıfları.", max_h="100mm")}

  <div class="page-break"></div>
  <h3>6.6.2. UML Sıralama (Sequence) Diyagramları</h3>
  <p>Sistemin en kritik iki uçtan uca akışı UML Sıralama Diyagramlarıyla modellenmiştir. Şekil 7, kullanıcının antrenman oturumunu tamamlamasıyla birlikte Brzycki 1RM ve Ainsworth MET hesabının yapılıp <code>ClosedLoopSyncService</code> üzerinden günlük kalori/protein kotasının <b>&lt;300 ms</b> içinde güncellenmesini gösterir. Şekil 8 ise Alerjen Güvenlik Katmanı eşliğinde ChromaDB vektör aramasını ve Google OR-Tools ILP çözücüsünün sıkı bütçe durumunda (<code>alt [INFEASIBLE]</code>) gevşetilmiş kısıt B Planına geçişini detaylandırır.</p>
  {fig("design/diagrams/diag_07_sequence_workout_sync.png", "<b>Şekil 7:</b> UML Sıralama Diyagramı 1 — Antrenman Kaydı, Brzycki 1RM ve Kapalı Çevrim Kalori/Protein Senkronizasyonu.", max_h="106mm")}
  {fig("design/diagrams/diag_08_sequence_rag_ilp.png", "<b>Şekil 8:</b> UML Sıralama Diyagramı 2 — Alerjen Kalkanlı ChromaDB RAG Tarif Önerisi ve OR-Tools ILP Sepet Optimizasyonu.", max_h="108mm")}

  <div class="page-break"></div>
  <h3>6.6.3. UML Aktivite (Activity) ve Durum (State) Diyagramları</h3>
  <p>Şekil 9, serbest metinle girilen öğün ve takviyelerin Spring AI NER tarafından ayrıştırılmasını, belirsiz porsiyonlarda kullanıcı onay döngüsünü ve kreatin tespiti halinde su hedefine otomatik <code>+500 ml</code> eklenmesini kulvarlı (swimlane) aktivite akışıyla sunar. Şekil 10 ise Antrenman Oturumu (<code>WorkoutSession</code>) ile ILP Alışveriş Sepetinin (<code>ShoppingList</code>) yaşam döngüsü durum geçişlerini göstermektedir.</p>
  {fig("design/diagrams/diag_09_activity_nlp_meal.png", "<b>Şekil 9:</b> UML Aktivite (Activity) Diyagramı — Doğal Dil Öğün Ayrıştırma ve Kreatin +500 ml Otomatik Su Akışı.", max_h="106mm")}
  {fig("design/diagrams/diag_10_state_diagram.png", "<b>Şekil 10:</b> UML Durum (State) Diyagramları — (A) Antrenman Oturumu ve (B) ILP Alışveriş Sepeti Durum Makineleri.", max_h="106mm")}

  <div class="page-break"></div>
  <h3>6.6.4. UML Bileşen (Component) Diyagramı ve Veri Akış Diyagramı (DFD Level 1)</h3>
  <p>Şekil 11'in üst bölümünde dağıtım birimleri arasındaki arayüz sözleşmeleri (React SPA → Spring Boot REST → SQLite JDBC / ChromaDB HTTP / Open Food Facts HTTPS), alt bölümünde ise sistemin beş ana veri işleme süreci (<code>P1–P5</code>) ile dört veri deposu (<code>D1–D4</code>) arasındaki veri akışı (DFD Level 1) gösterilmiştir.</p>
  {fig("design/diagrams/diag_11_component_dfd.png", "<b>Şekil 11:</b> (A) UML Bileşen (Component) Diyagramı ve (B) Veri Akış Diyagramı (DFD — Level 1).", max_h="132mm")}

  <h2>6.7. Harici Servis ve Kimlik Doğrulama Entegrasyonları</h2>
  <ul>
    <li><b>Stateless JWT Kimlik Doğrulama:</b> Spring Security 6 üzerinde <code>OncePerRequestFilter</code> tabanlı <code>JwtAuthenticationFilter</code> her istekte HS256 imzalı token'ı doğrular; CORS politikası yalnızca React SPA kökenine izin verir.</li>
    <li><b>Spring AI ↔ ChromaDB &amp; Yerel ONNX Embedding:</b> <code>TransformersEmbeddingModel</code> ile <code>all-MiniLM-L6-v2</code> JVM içinde yerel olarak çalışır; harici ücretli embedding API çağrısı yapılmadan ChromaDB konteynerine (<code>http://vector-chromadb:8000</code>) REST üzerinden bağlanır.</li>
    <li><b>Open Food Facts Entegrasyonu:</b> Spring <code>RestClient</code> + Resilience4j Circuit Breaker ile ürün besin/alerjen bilgileri çekilir ve çevrimdışı çalışma için yerel SQLite <code>market_products</code> tablosunda önbelleklenir.</li>
  </ul>
</section>

<!-- ======================================================================= -->
<!-- 7. TEST VE DEĞERLENDİRME PLANI                                          -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">7</span>Test ve Değerlendirme Planı</h1>

  <h2>7.1. Doğrulama (Verification) ve Geçerleme (Validation) Yaklaşımı</h2>
  <p>Sistemin hem teknik tasarıma uygunluğu hem de gerçek kullanıcı beklentilerini karşılama düzeyi iki tamamlayıcı eksende değerlendirilecektir:</p>
  <ul>
    <li><b>Doğrulama (Verification — "Sistemi doğru inşa ettik mi?"):</b> Her gereksinimin (FR-01–FR-14, NFR-01–NFR-08), matematiksel denklemin (Mifflin-St Jeor, Brzycki 1RM, Ainsworth MET, OR-Tools ILP kısıtları) ve güvenlik kuralının (JWT, %0 alerjen ihlali) otomatik birim, entegrasyon ve sistem testleriyle kod düzeyinde kanıtlanması.</li>
    <li><b>Geçerleme (Validation — "Doğru sistemi inşa ettik mi?"):</b> Bahar döneminde en az 10 hedef kullanıcıyla (sporcular ve öğrenciler) görev temelli kullanılabilirlik testi (öğün kaydı, ikame seçimi, kiler tarifi ve sepet oluşturma süreleri) ve SUS (System Usability Scale) anketi uygulanarak gerçek faydanın ölçülmesi.</li>
  </ul>

  <h2>7.2. Test Türleri, Test Ortamı, Test Verisi ve Hata Takibi</h2>
  <ul>
    <li><b>Birim Testleri (Unit Test):</b> Java Spring Boot iş mantığı için <b>JUnit 5 + Mockito</b> (hedef: JaCoCo satır kapsamı ≥ %80); React bileşenleri için <b>Vitest + React Testing Library</b>.</li>
    <li><b>Entegrasyon Testleri (Integration Test):</b> <b>SpringBootTest + MockMvc + Testcontainers</b> ile Controller → Service → SQLite (in-memory/test DB) → ChromaDB akışlarının uçtan uca doğrulanması.</li>
    <li><b>Sistem ve API Testleri:</b> <b>Postman / Newman</b> ile 22 REST uç noktasının pozitif/negatif sözleşme testleri; <b>Playwright / Selenium</b> ile 6 React ekranının tarayıcı otomasyonu; <b>k6 / JMeter</b> ile 50 eşzamanlı kullanıcı yük testi.</li>
    <li><b>Test Verisi ve Gizlilik:</b> Testlerde gerçek kişilere ait veri kullanılmayacak; 20 sentetik kullanıcı profili (farklı alerjen/bütçe/hedef kombinasyonları), 300 etiketli Türkçe NLP öğün cümlesi ve temizlenmiş açık tarif/egzersiz verileri kullanılacaktır.</li>
    <li><b>Hata Takibi Süreci:</b> Tespit edilen tüm hatalar GitHub Issues üzerinde standart şablonla (Adımlar, Beklenen, Gerçekleşen, Log Trace-ID) açılacak; <b>P0-Kritik</b> (alerjen sızıntısı, auth açığı, veri kaybı), <b>P1-Yüksek</b> (hesap/ILP hatası), <b>P2-Orta</b> (UI hizalama) ve <b>P3-Düşük</b> öncelik etiketleriyle sprint panosunda kapatılacaktır.</li>
  </ul>

  <h2>7.3. Test Senaryoları Tablosu (20 Pozitif ve Negatif Senaryo)</h2>
  <p>Aşağıdaki tabloda tüm kritik gereksinimler ve kullanım senaryoları için hem normal (pozitif) hem de hatalı/sınır (negatif) test senaryoları tanımlanmıştır. Bahar dönemindeki uygulama sonrası "Gerçekleşen Sonuç" ve "Durum" sütunları canlı test koşumlarıyla güncellenecektir.</p>

  <div class="tbl-caption">Tablo 12 — Sistem Test Senaryoları Matrisi (TS-01 – TS-20)</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:7%;">No</th><th style="width:10%;">Gerek./UC</th><th style="width:9%;">Tür</th><th style="width:27%;">Test Girdisi</th><th style="width:27%;">Beklenen Sonuç</th><th style="width:11%;">Gerçekleşen</th><th style="width:9%;">Durum</th></tr>
    </thead>
    <tbody>
      <tr><td><b>TS-01</b></td><td>FR-01 / UC-01</td><td>Pozitif</td><td>Geçerli e-posta ve güçlü parola ile <code>POST /auth/login</code></td><td><code>200 OK</code> ve geçerli HS256 JWT token döner.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-02</b></td><td>FR-01 / NFR-04</td><td>Negatif</td><td>Geçersiz/süresi dolmuş JWT ile <code>GET /profile/me</code></td><td><code>401 Unauthorized</code> döner; profil verisi sızmaz.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-03</b></td><td>FR-02 / UC-09</td><td>Pozitif</td><td>Kadın, 59.5 kg, 168 cm, 22 yaş, Clean Bulk</td><td>BMR=1.374 kcal, TDEE=2.130 kcal, Hedef=2.380 kcal (±0.5).</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-04</b></td><td>FR-02</td><td>Negatif</td><td>Negatif kilo (<code>-5 kg</code>) veya yaş=<code>5</code></td><td><code>400 Bad Request</code> Bean Validation hata mesajı.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-05</b></td><td>FR-03 / NFR-05</td><td>Pozitif</td><td>Alerjen=<code>[sut_laktoz, kuruyemis]</code> ile RAG sorgusu</td><td>Dönen Top-5 tarifin hiçbirinde laktoz/kuruyemiş bulunmaz (%0).</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-06</b></td><td>FR-03</td><td>Negatif</td><td>Alerjenli malzeme içeren tarifin zorla öğün önerisine sokulması</td><td><code>AllergenGuardService</code> engeller, <code>422</code> uyarı döner.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-07</b></td><td>FR-04 / UC-03</td><td>Pozitif</td><td>4 gün/hafta, orta seviye, tam salon ekipmanı</td><td>Upper/Lower 4 günlük dengeli split üretilir.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-08</b></td><td>FR-05 / UC-10</td><td>Pozitif</td><td><code>Barbell Bench Press</code> için <code>availableEq=dumbbell</code></td><td><code>Flat Dumbbell Bench Press</code> %90+ uyumla 1. sırada döner.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-09</b></td><td>FR-06 / UC-04</td><td>Pozitif</td><td>Bench Press: 4 set × 8 tekrar × 55 kg</td><td>Brzycki 1RM = <b>68.3 kg</b>, Hacim = <b>1.760 kg</b>.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-10</b></td><td>FR-06</td><td>Negatif</td><td>Tekrar sayısı = <code>37</code> (Brzycki payda ≤ 0 sınır değeri)</td><td><code>400 Bad Request</code> (tekrar 1–30 aralığı kısıtı).</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-11</b></td><td>FR-07 / NFR-01</td><td>Pozitif</td><td>55 dk, 6.0 MET, 59.5 kg, RPE=8 antrenman tamamlama</td><td>Kalori kotası +344/+465 kcal &amp; protein +16g, yanıt <b>&lt;300 ms</b>.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-12</b></td><td>FR-09 / NFR-06</td><td>Pozitif</td><td>50 kiler test sorgusunda ChromaDB RAG vs. TF-IDF</td><td>RAG <b>P@5 ≥ 0.80</b>, <b>NDCG@5 ≥ 0.82</b> ve TF-IDF'ten yüksek.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-13</b></td><td>FR-09</td><td>Negatif</td><td>Boş kiler listesi ile RAG tarif önerisi çağrısı</td><td><code>400 Bad Request</code> "En az 1 malzeme seçiniz" uyarısı.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-14</b></td><td>FR-10 / NFR-06</td><td>Pozitif</td><td>"180g tavuk göğsü, 1 tabak bulgur, 1 ölçek whey"</td><td>3 varlık doğru ayrıştırılır (<b>F1 ≥ 0.85</b>, <b>MAE ≤ 45 kcal</b>).</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-15</b></td><td>FR-10</td><td>Negatif</td><td>Anlamsız metin: "asdfgh 12345"</td><td><code>422 Unprocessable Entity</code> + kullanıcı düzeltme önerisi.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-16</b></td><td>FR-11 / UC-13</td><td>Pozitif</td><td><code>POST /supplements/log</code> (Kreatin, 5g)</td><td>Günlük su hedefi otomatik <b>+500 ml</b> artar (3000→3500 ml).</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-17</b></td><td>FR-12 / NFR-06</td><td>Pozitif</td><td>Eksik 6 ürün + kiler düşümü + Bütçe=550 ₺ ILP çözümü</td><td>Toplam ≤ 550 ₺ (%100 uyum), standart sepete göre <b>≥ %15 tasarruf</b>.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-18</b></td><td>FR-13 / UC-14</td><td>Negatif</td><td>İmkânsız düşük bütçe tavanı (<code>B_max = 50 ₺</code>)</td><td>Uygulama çökmez; <code>relaxed_mode=true</code> ile B Planı sepeti ve uyarı döner.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-19</b></td><td>NFR-03</td><td>Yük</td><td>50 eşzamanlı kullanıcı dashboard + arama isteği (k6)</td><td>Hata oranı &lt; %1, p95 yanıt süresi ≤ 300 ms (CRUD).</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>TS-20</b></td><td>NFR-07</td><td>Kabul</td><td>10 hedef kullanıcıyla uçtan uca görev tamamlama testi</td><td>Görev tamamlama ≥ %90, öğün kaydı ≤ 15 sn, SUS ≥ 80.</td><td>Bahar'da koşulacak</td><td><span class="b b-v">Planlandı</span></td></tr>
    </tbody>
  </table>

  <h2>7.4. Değerlendirme Metrikleri, Kıyaslama (Benchmarking) ve Kabul Ölçütleri</h2>
  <p>Vize raporundaki bilimsel kıyaslama taahhüdüne sadık kalınarak her yapay zekâ ve optimizasyon modülü bir temel yöntemle (baseline) karşılaştırılacak ve hata analizi (porsiyon sapması, sıkı bütçe ILP davranışı, MET kalori sapması) raporlanacaktır. Seçilen metriklerin gerekçesi: öneri sistemlerinde sıralama kalitesi yalnızca doğrulukla değil üst sıralardaki isabetle ölçüldüğünden <b>Precision@5 ve NDCG@5</b>; NLP varlık sınıflandırmasında dengesiz etiket dağılımı nedeniyle <b>Macro-F1</b>; kalori tahmininde uç hataları yakalamak için <b>MAE ve RMSE</b>; yöneylem optimizasyonunda ise fizibilite ve ekonomik etki için <b>Bütçe Uyum Oranı ve Tasarruf %</b> seçilmiştir.</p>

  <div class="tbl-caption">Tablo 13 — Gereksinim Bazlı Kabul Ölçütleri ve Benchmarking Hedef Matrisi</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:20%;">Modül / Problem</th><th style="width:22%;">Kıyaslama (Baseline vs. Önerilen)</th><th style="width:24%;">Kullanılan Metrikler</th><th style="width:34%;">Sayısal Kabul Ölçütü (Başarı Şartı)</th></tr>
    </thead>
    <tbody>
      <tr><td><b>RAG Tarif Önerisi</b> (FR-09)</td><td>TF-IDF Kosinüs vs. ChromaDB Dense RAG (<code>all-MiniLM-L6-v2</code>)</td><td>Precision@5, Recall@5, NDCG@5, Gecikme</td><td><b>Precision@5 ≥ 0.80</b>, <b>NDCG@5 ≥ 0.82</b>, yanıt ≤ 1.5 sn, alerjen ihlali = <b>%0</b>.</td></tr>
      <tr><td><b>NLP Öğün Ayrıştırma</b> (FR-10)</td><td>Regex/Kural Tabanlı vs. Spring AI NER Ayrıştırma</td><td>Accuracy, Precision, Recall, Macro-F1, MAE, RMSE</td><td><b>Macro-F1 ≥ 0.85</b>, kalori tahmininde <b>MAE ≤ 45 kcal</b> ve <b>RMSE ≤ 65 kcal</b>.</td></tr>
      <tr><td><b>ILP Sepet Optimizasyonu</b> (FR-12, FR-13)</td><td>Sezgisel/Standart Seçim vs. Google OR-Tools CBC ILP</td><td>Kısıt Karşılama %, Maliyet Tasarruf %, Çözüm Süresi</td><td><b>%100 bütçe uyumu</b>, standart sepete göre <b>≥ %15–%20 tasarruf</b>, çözüm ≤ 500 ms.</td></tr>
      <tr><td><b>Kapalı Çevrim &amp; 1RM</b> (FR-02, 06, 07, 11)</td><td>Statik Kalori Kotası vs. Dinamik MET + RPE Senkron</td><td>Formül Doğruluğu, Yanıt Süresi, Birim Test Kapsamı</td><td>Mifflin-St Jeor &amp; Brzycki <b>%100 tutarlılık</b>, senkron <b>&lt; 300 ms</b>, JaCoCo <b>≥ %80</b>.</td></tr>
      <tr><td><b>Kullanılabilirlik &amp; Güvenlik</b> (NFR-04, 07)</td><td>Manuel Gramaj Arama vs. Tek Cümlelik Doğal Dil UI</td><td>Görev Süresi, Tamamlama %, SUS, CVE Sayısı</td><td>Öğün kaydı <b>≤ 15 sn</b>, SUS <b>≥ 80</b>, SonarQube/Trivy <b>0 Kritik zafiyet</b>.</td></tr>
    </tbody>
  </table>
</section>

<!-- ======================================================================= -->
<!-- 8. PROJE YÖNETİMİ                                                       -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">8</span>Proje Yönetimi</h1>

  <h2>8.1. İş Paketleri, Görev Dağılımı, Kilometre Taşları ve Sürüm Kontrolü</h2>
  <p>Proje bireysel olarak <b>Elif Kavak</b> sorumluluğunda, ikişer haftalık iterasyonlara dayalı <b>Agile / Scrum</b> yaklaşımıyla yönetilmektedir. Tüm kodlar, veri ön işleme betikleri, arayüz mockupları ve diyagramlar <b>Git ve GitHub</b> (<code>https://github.com/eceelifk/akillibeslenmsporasistan-.git</code>) üzerinde sürüm kontrolü altında tutulmaktadır. 295 MB boyutundaki ham Food.com CSV dosyası ve taslak raporlar <code>.gitignore</code> ile hariç tutularak depo temizliği korunmuştur. Branch stratejisi olarak kararlı sürümler için <code>main</code>, entegrasyon için <code>dev</code> ve modül bazlı <code>feature/*</code> dalları kullanılmaktadır.</p>

  <div class="tbl-caption">Tablo 14 — Güz ve Bahar Dönemi İş Paketleri (Work Packages) ve Kilometre Taşları</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:7%;">Kod</th><th style="width:31%;">İş Paketi Açıklaması</th><th style="width:12%;">Sorumlu</th><th style="width:15%;">Tarih / Hafta</th><th style="width:10%;">Tahmini Süre</th><th style="width:13%;">Kilometre Taşı</th><th style="width:12%;">Durum</th></tr>
    </thead>
    <tbody>
      <tr><td><b>WP1</b></td><td>Problem tanımı, pazar/literatür taraması ve Vize Raporu</td><td>Elif Kavak</td><td>G1–G5 (Eyl–Kas)</td><td>5 Hafta</td><td><b>M1:</b> Vize (05 Kas)</td><td><span class="b b-ok">Tamamlandı</span></td></tr>
      <tr><td><b>WP2</b></td><td>Veri toplama, null/aykırı temizliği, alerjen &amp; MET zenginleştirme</td><td>Elif Kavak</td><td>G4–G9 (Eki–Kas)</td><td>6 Hafta</td><td><b>M2:</b> Temiz Veri</td><td><span class="b b-ok">Tamamlandı</span></td></tr>
      <tr><td><b>WP3</b></td><td>FR/NFR analizi, 14 UML/ER/Mimari diyagramı ve 6 React UI Mockup</td><td>Elif Kavak</td><td>G8–G12 (Kas–Ara)</td><td>5 Hafta</td><td>Tasarım Dondurma</td><td><span class="b b-ok">Tamamlandı</span></td></tr>
      <tr><td><b>WP4</b></td><td>Test &amp; DevOps planlama, Güz Final Raporu ve Sunum hazırlığı</td><td>Elif Kavak</td><td>G11–G14 (Ara 2026)</td><td>4 Hafta</td><td><b>M3:</b> Final (27 Ara)</td><td><span class="b b-med">Devam Ediyor</span></td></tr>
      <tr><td><b>WP5</b></td><td>Java Spring Boot 3.x iskeleti, JWT Security ve 12 SQLite tablosu</td><td>Elif Kavak</td><td>B1–B4 (Şub–Mar)</td><td>4 Hafta</td><td><b>M4:</b> Core API</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>WP6</b></td><td>GymFit Split, Brzycki 1RM, Akıllı İkame, Supplement &amp; Kapalı Çevrim</td><td>Elif Kavak</td><td>B3–B6 (Mar 2027)</td><td>4 Hafta</td><td>Spor Motoru MVP</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>WP7</b></td><td>Spring AI (ChromaDB RAG, NER), Alerjen Kalkanı ve OR-Tools ILP</td><td>Elif Kavak</td><td>B5–B9 (Mar–Nis)</td><td>5 Hafta</td><td><b>M5:</b> AI &amp; ILP</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>WP8</b></td><td>React 18 + TypeScript 6 ekran geliştirme ve API entegrasyonu</td><td>Elif Kavak</td><td>B7–B11 (Nis–May)</td><td>5 Hafta</td><td>UI Entegrasyon</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>WP9</b></td><td>Docker Compose, GitHub Actions CI/CD, Prometheus &amp; SonarQube</td><td>Elif Kavak</td><td>B10–B12 (May 2027)</td><td>3 Hafta</td><td>DevOps Yayını</td><td><span class="b b-v">Planlandı</span></td></tr>
      <tr><td><b>WP10</b></td><td>Benchmarking, Hata Analizi, JUnit/Playwright/SUS Testleri ve Teslim</td><td>Elif Kavak</td><td>B11–B14 (May 2027)</td><td>4 Hafta</td><td><b>M6:</b> Nihai Teslim</td><td><span class="b b-v">Planlandı</span></td></tr>
    </tbody>
  </table>

  <h2>8.2. Proje Yönetimi Gantt Şeması (28 Hafta)</h2>
  {fig("design/diagrams/diag_12_gantt_chart.png", "<b>Şekil 12:</b> Güz ve Bahar Dönemi (28 Hafta) İş Paketleri ve Kilometre Taşları Gantt Şeması.", max_h="92mm")}
</section>

<!-- ======================================================================= -->
<!-- 9. DEVOPS PLANLAMASI                                                    -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">9</span>DevOps Planlaması</h1>

  <h2>9.1. CI/CD, Containerization, Orkestrasyon, İzleme ve DevSecOps Yaklaşımı</h2>
  <p>Bahar dönemindeki yazılım geliştirme sürecinde hata riskini azaltmak, "benim bilgisayarımda çalışıyordu" sorununu ortadan kaldırmak ve sürekli kalite güvencesi sağlamak amacıyla uçtan uca bir <b>DevOps ve DevSecOps</b> hattı tasarlanmıştır:</p>
  <ul>
    <li><b>Sürekli Entegrasyon (CI — GitHub Actions):</b> <code>dev</code> veya <code>main</code> dalına yapılan her push/Pull Request sonrasında <code>.github/workflows/ci.yml</code> otomatik tetiklenir; arka uçta Maven (<code>mvn clean verify</code>) ile JUnit 5/Mockito testleri, ön yüzde <code>npm ci &amp;&amp; npm test</code> (Vitest) çalıştırılır. JaCoCo kapsamı %80'in altına düşerse derleme başarısız sayılır.</li>
    <li><b>Containerization (Docker &amp; Docker Compose):</b> Uygulamanın üç bileşeni (<code>frontend-react</code> Nginx imajı, <code>backend-springboot</code> Eclipse Temurin JDK 21 Alpine multi-stage imajı ve <code>vector-chromadb</code>) <code>docker-compose.yml</code> ile tek komutta izole bir köprü ağında (bridge network) ayağa kaldırılır; SQLite ve ChromaDB verileri kalıcı <code>Docker Volumes</code> üzerinde korunur.</li>
    <li><b>Orkestrasyon (Minikube / Kubernetes):</b> Yerel MVP dağıtımında Docker Compose hafif ve yeterli olmakla birlikte, kullanıcı sayısı arttığında (NFR-03 ölçekleme senaryosu) <code>backend-springboot</code> servisinin yatay ölçeklenmesi (HPA) ve Liveness/Readiness sağlık kontrolleri için <b>Minikube</b> üzerinde Kubernetes manifestleri doğrulanacaktır.</li>
    <li><b>İzleme ve Loglama (Monitoring &amp; Logging):</b> Spring Boot Actuator üzerinden açılan <code>/actuator/health</code> ve <code>/actuator/prometheus</code> metrikleri <b>Prometheus</b> ile toplanıp <b>Grafana</b> panosunda (p95 yanıt süresi, JVM bellek, ILP/RAG çözüm süreleri) görselleştirilir. Logback yapısal JSON logları Trace-ID ile <b>ELK Stack</b> (Elasticsearch, Logstash, Kibana) üzerinde izlenir; KVKK gereği hassas alanlar log öncesi maskelenir.</li>
    <li><b>DevSecOps Güvenlik Taramaları:</b> <b>SonarQube Community Edition</b> ile SAST statik kod kalitesi/güvenlik analizi, <b>OWASP Dependency-Check / Dependabot</b> ile Maven/npm bağımlılık taraması ve <b>Trivy</b> ile Docker imajlarında CVE zafiyet taraması otomasyona bağlanır; kritik zafiyet bulunursa dağıtım (CD) kapısı otomatik engellenir.</li>
  </ul>

  <h2>9.2. DevOps Pipeline Diyagramı ve Araç Seçimi Gerekçeleri</h2>
  {fig("design/diagrams/diag_13_devops_pipeline.png", "<b>Şekil 13:</b> MOVA DevOps ve DevSecOps CI/CD Otomasyon Hattı, Docker Topolojisi ve İzleme Mimarisi.", max_h="95mm")}

  <div class="tbl-caption">Tablo 15 — CI/CD Adımları, Seçilen DevOps Araçları ve Tercih Gerekçeleri</div>
  <table class="data-table">
    <thead>
      <tr><th style="width:16%;">Aşama</th><th style="width:20%;">Seçilen Araç</th><th style="width:30%;">Hattaki Görevi</th><th style="width:34%;">Seçim Gerekçesi ve Projeye Faydası</th></tr>
    </thead>
    <tbody>
      <tr><td><b>Sürüm Kontrolü</b></td><td>Git + GitHub</td><td>Kaynak kod, diyagram ve PR inceleme</td><td>Ücretsiz, endüstri standardı, GitHub Actions ile yerleşik entegrasyon.</td></tr>
      <tr><td><b>CI/CD Otomasyonu</b></td><td>GitHub Actions</td><td>Otomatik derleme, test, imaj üretimi ve CD</td><td>Harici Jenkins sunucusu kurma yükü olmadan ücretsiz bulut runner desteği.</td></tr>
      <tr><td><b>Test &amp; Kapsam</b></td><td>JUnit 5, JaCoCo, Vitest, Newman</td><td>Birim, entegrasyon ve API duman testi</td><td>Spring Boot ve React ekosisteminin yerel standart test araçları; erken hata tespiti.</td></tr>
      <tr><td><b>DevSecOps</b></td><td>SonarQube Community, OWASP, Trivy</td><td>SAST, bağımlılık ve Docker CVE taraması</td><td>Açık kaynak/ücretsiz; sağlık verisi işleyen projede güvenlik açıklarını yayından önce keser.</td></tr>
      <tr><td><b>Container &amp; Ork.</b></td><td>Docker, Compose, Minikube</td><td>Ortam standardizasyonu ve K8s provası</td><td>Java 21 + React + ChromaDB çoklu servis yapısını tek komutla taşınabilir kılar.</td></tr>
      <tr><td><b>İzleme &amp; Loglama</b></td><td>Actuator, Prometheus, Grafana, ELK</td><td>Performans (&lt;300ms) ve yapısal hata takibi</td><td>NFR-01 ve NFR-02 yanıt süresi hedeflerinin gerçek zamanlı kanıtlanmasını sağlar.</td></tr>
    </tbody>
  </table>
</section>

<!-- ======================================================================= -->
<!-- 10. SONUÇ VE KAYNAKÇA                                                   -->
<!-- ======================================================================= -->
<section class="page-break">
  <h1><span class="sec-num">10</span>Sonuç ve Kaynakça</h1>

  <h2>10.1. Sonuç ve Bahar Dönemine Geçiş Yol Haritası</h2>
  <p>Bu Güz Dönemi Final Analiz ve Tasarım Raporu kapsamında, <b>MOVA (Yapay Zekâ Tabanlı Kişiselleştirilmiş Beslenme, Egzersiz ve Akıllı Alışveriş Asistanı)</b> projesinin gereksinim analizi, veri mühendisliği, teknik sistem mimarisi, arayüz tasarımı, test/kabul stratejisi, 28 haftalık proje yönetimi ve DevOps planlaması uçtan uca tamamlanmıştır.</p>
  <p>Vize raporunda taahhüt edilen <b>9 ölçülebilir hedefin tamamı</b> (Mifflin-St Jeor metabolik profilleme, kişiselleştirilmiş split ve akıllı egzersiz ikamesi, Brzycki 1RM ve hacim analitiği, ChromaDB + <code>all-MiniLM-L6-v2</code> RAG tarif önerisi, %0 ihlal garantili Alerjen Güvenlik Katmanı, &lt;300 ms kapalı çevrim kalori/protein senkronizasyonu, kreatin +500 ml otomatik sulu akıllı supplement takibi, doğal dil NER öğün kaydı ve bütçe kısıtlı ILP sepet optimizasyonu) BLG403 zorunlu back-end standardı olan <b>Java Spring Boot 3.x</b>, modern <b>React 18</b> arayüzü ve hafif yerel <b>SQLite + ChromaDB</b> altyapısı üzerinde eksiksiz modellenmiştir. Ayrıca gerçek veri kümelerindeki tüm eksik ve aykırı değerler (<code>turkish_recipes_3320.json</code> ve <code>exercises.json</code>) tekrar üretilebilir Python ön işleme hattıyla temizlenerek %0 eksik değer düzeyine indirilmiştir.</p>
  <p>Bahar dönemine girerken hiçbir mimari belirsizlik bırakılmamış olup; 12 SQLite tablosu, 22 REST API uç noktası, 20 test senaryosu, 6 yüksek çözünürlüklü React ekran tasarımı ve GitHub Actions + Docker Compose hattı doğrudan uygulama (implementation) fazına hazır yol haritası olarak teslim edilmektedir.</p>

  <h2>10.2. Kaynakça (APA 7)</h2>
  <div class="ref-item">Ainsworth, B. E., Haskell, W. L., Herrmann, S. D., Meckes, N., Bassett, D. R., Tudor-Locke, C., Greer, J. L., Vezina, J., Whitt-Glover, M. C., &amp; Leon, A. S. (2011). 2011 Compendium of Physical Activities: A second update of codes and MET values. <i>Medicine &amp; Science in Sports &amp; Exercise</i>, 43(8), 1575–1581. https://doi.org/10.1249/MSS.0b013e31821ece12</div>
  <div class="ref-item">Alvarez, D., &amp; Martinez, P. (2022). Automated grocery shopping list optimization under nutritional and budget constraints. <i>Computers &amp; Operations Research</i>, 145, 105872. https://doi.org/10.1016/j.cor.2022.105872</div>
  <div class="ref-item">Brzycki, M. (1993). Strength testing—Predicting a one-rep max from reps-to-fatigue. <i>Journal of Physical Education, Recreation &amp; Dance</i>, 64(1), 88–90. https://doi.org/10.1080/07303084.1993.10606684</div>
  <div class="ref-item">Chen, S., Zhang, M., &amp; Liu, Y. (2023). Nutrient-aware personalized meal recommendation using structured food knowledge and constraint verification. <i>IEEE Transactions on Big Data</i>, 9(4), 1102–1115. https://doi.org/10.1109/TBDATA.2023.3245678</div>
  <div class="ref-item">Google OR-Tools. (2024). <i>OR-Tools: Google's software suite for combinatorial optimization (Java API)</i>. https://developers.google.com/optimization</div>
  <div class="ref-item">Gupta, A., Tanwar, M., &amp; Garg, P. (2023). A real-time exercise tracker and conversational diet recommender. In <i>Proceedings of the IEEE International Conference on Advance Computing and Innovative Technologies (IATMSI)</i> (pp. 112–117). IEEE.</div>
  <div class="ref-item">Kumar, R., &amp; Singh, A. (2023). Personalized workout recommendation and progressive overload tracking system using machine learning. <i>SN Computer Science</i>, 4(3), 210–222. https://doi.org/10.1007/s42979-023-01712-4</div>
  <div class="ref-item">Li, S. (2019). <i>Food.com recipes and user interactions dataset</i> [Veri kümesi]. Kaggle Datasets. https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions</div>
  <div class="ref-item">Mifflin, M. D., St Jeor, S. T., Hill, L. A., Scott, B. J., Daugherty, F. A., &amp; Koh, Y. O. (1990). A new predictive equation for resting energy expenditure in healthy individuals. <i>The American Journal of Clinical Nutrition</i>, 51(2), 241–247. https://doi.org/10.1093/ajcn/51.2.241</div>
  <div class="ref-item">Open Food Facts. (2024). <i>Open Food Facts free food products database</i> [Açık veri kümesi]. https://world.openfoodfacts.org/</div>
  <div class="ref-item">Ramesh, S., Sharma, V. K., &amp; Tiwari, A. K. (2023). AI-based recommendation system for weight management using user feedback and health metrics. In <i>Proceedings of the 5th International Conference on Emerging Research in Electronics, Computer Science and Technology (ICERECT)</i> (pp. 1–6). IEEE.</div>
  <div class="ref-item">Reimers, N., &amp; Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese BERT-Networks (all-MiniLM-L6-v2). In <i>Proceedings of EMNLP-IJCNLP</i> (pp. 3982–3992). ACL.</div>
  <div class="ref-item">Ribeiro, H., Silva, J., &amp; Santos, M. (2024). Healthy personalized recipe recommendations for weekly meal planning. <i>MDPI Computers</i>, 13(1), 1–19. https://doi.org/10.3390/computers13010001</div>
  <div class="ref-item">Spring. (2024). <i>Spring Boot 3.x &amp; Spring AI Reference Documentation</i>. Broadcom / VMware. https://docs.spring.io/spring-ai/reference/</div>
  <div class="ref-item">Wang, L., Patel, K., &amp; Davis, R. (2023). Pic2Plate: Fridge-to-recipe recommendation and zero-waste meal planning using vision-language models. In <i>Proceedings of the ACM International Conference on Multimedia Systems (MMSys)</i> (pp. 112–124). https://doi.org/10.1145/3587819.3590978</div>
  <div class="ref-item">Wickramasinghe, K., &amp; Fernando, D. (2022). Recommender system based on food and exercise ontologies. In <i>Proceedings of the IEEE International Conference on Advances in ICT (SLAAI-ICAI)</i> (pp. 45–51). IEEE.</div>
  <div class="ref-item">Yuhonas. (2024). <i>Free Exercise DB: Open public domain exercise dataset</i> [Veri kümesi]. GitHub. https://github.com/yuhonas/free-exercise-db</div>

  <div class="callout-green" style="margin-top:16px;">
    <div class="callout-title" style="color:#065F46;">Akademik Dürüstlük Beyanı</div>
    Bu raporda yer alan tüm analizler, diyagramlar, arayüz tasarımları, veri ön işleme sonuçları ve değerlendirme planı doğrudan MOVA bitirme projesi kapsamında hazırlanmış; yararlanılan tüm akademik çalışmalar, veri kümeleri ve teknik dokümantasyonlar APA 7 standartlarına uygun olarak kaynaklandırılmıştır.
  </div>
</section>

</body>
</html>
"""

import re
import fitz

html_path = os.path.join(OUT_DIR, "BLG403_Guz_Final_Raporu.html")
pdf_path = os.path.join(OUT_DIR, "BLG403_Guz_Final_Analiz_ve_Tasarim_Raporu.pdf")


def render_pdf(html_str):
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_str)
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        f"file:///{html_path.replace(os.sep, '/')}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr)


# Pass 1: Render and measure exact real page numbers for every TOC entry
render_pdf(html_content)
doc = fitz.open(pdf_path)

toc_markers = [
    ("1. Kapak Sayfası", None, 1),
    ("2. İçindekiler", None, 2),
    ("3. Giriş", "3.1. Problem Tanımı", None),
    ("3.1. Problem Tanımı, Arka Plan ve Motivasyon", "3.1. Problem Tanımı", None),
    ("3.2. Projenin Amacı ve Vize–Final Mimari Uyum Revizyonu", "3.2. Projenin Amacı", None),
    ("3.3. Proje Kapsamı (Kapsam Dahili ve Kapsam Dışı Unsurlar)", "3.3. Proje Kapsamı", None),
    ("3.4. Raporun Yapısı", "3.4. Raporun Yapısı", None),
    ("4. Gereksinim Analizi", "4.1. Hedef Kullanıcılar", None),
    ("4.1. Hedef Kullanıcılar, Paydaşlar ve Roller", "4.1. Hedef Kullanıcılar", None),
    ("4.2. Kullanıcı Hikâyeleri (User Stories)", "4.2. Kullanıcı Hikâyeleri", None),
    ("4.3. Fonksiyonel Gereksinimler Matrisi (FR-01 – FR-14)", "4.3. Fonksiyonel Gereksinimler", None),
    ("4.4. Fonksiyonel Olmayan Gereksinimler Matrisi (NFR-01 – NFR-08)", "4.4. Fonksiyonel Olmayan", None),
    ("4.5. UML Kullanım Senaryosu (Use Case) Diyagramı", "4.5. UML Kullanım Senaryosu", None),
    ("4.6. Kısıtlar, Varsayımlar ve Risk Analizi (B Planı)", "4.6. Kısıtlar, Varsayımlar", None),
    ("5. Veri Kaynakları ve Veri Yönetimi", "5.1. Veri Kaynakları", None),
    ("5.1. Veri Kaynakları ve Veri Kümeleri Tanıtım Tablosu", "5.1. Veri Kaynakları", None),
    ("5.2. Gerçek Örnek Veri Kayıtları ve Veri Sözlüğü", "5.2. Gerçek Örnek Veri", None),
    ("5.3. Veri Toplama, Eksik Değer Doldurma, Aykırı Değer Temizliği ve Alerjen Etiketleme", "5.3. Veri Toplama", None),
    ("5.4. Etiketleme Süreci, Veri Bölme ve Veri Sızıntısı (Data Leakage) Önlemleri", "5.4. Etiketleme Süreci", None),
    ("5.5. Kişisel Veri Gizliliği (KVKK), Güvenlik ve Lisans Koşulları", "5.5. Kişisel Veri Gizliliği", None),
    ("6. Sistem Tasarımı", "6.1. Genel Sistem Mimarisi", None),
    ("6.1. Genel Sistem Mimarisi ve Katmanlı Mimari Gerekçesi", "6.1. Genel Sistem Mimarisi", None),
    ("6.2. Java Spring Boot Katman ve Paket Yapısı", "6.2. Java Spring Boot", None),
    ("6.3. Front-End Tasarımı (React 18 SPA, Ekran Geçiş Akışı ve 6 UI Mockup)", "6.3. Front-End Tasarımı", None),
    ("6.4. Back-End REST API Tasarım Tablosu (22 Uç Nokta)", "6.4. Back-End REST API", None),
    ("6.5. Veritabanı Tasarımı ve ER Diyagramı (12 SQLite Tablosu)", "6.5. Veritabanı Tasarımı", None),
    ("6.6. UML Diyagramları (Class, Sequence, Activity, State, Component) ve DFD", "6.6. UML Diyagramları", None),
    ("6.7. Harici Servis ve Kimlik Doğrulama Entegrasyonları", "6.7. Harici Servis", None),
    ("7. Test ve Değerlendirme Planı", "7.1. Doğrulama", None),
    ("7.1. Doğrulama (Verification) ve Geçerleme (Validation) Yaklaşımı", "7.1. Doğrulama", None),
    ("7.2. Test Türleri, Ortamı, Test Verisi ve Hata Takibi", "7.2. Test Türleri", None),
    ("7.3. Test Senaryoları Tablosu (20 Pozitif ve Negatif Senaryo)", "7.3. Test Senaryoları", None),
    ("7.4. Değerlendirme Metrikleri, Kıyaslama (Benchmarking) ve Kabul Ölçütleri", "7.4. Değerlendirme Metrikleri", None),
    ("8. Proje Yönetimi", "8.1. İş Paketleri", None),
    ("8.1. İş Paketleri, Görev Dağılımı, Kilometre Taşları ve Sürüm Kontrolü", "8.1. İş Paketleri", None),
    ("8.2. Proje Yönetimi Gantt Şeması (28 Hafta)", "8.2. Proje Yönetimi Gantt", None),
    ("9. DevOps Planlaması", "9.1. CI/CD", None),
    ("9.1. CI/CD, Containerization, Orkestrasyon, İzleme ve DevSecOps Yaklaşımı", "9.1. CI/CD", None),
    ("9.2. DevOps Pipeline Diyagramı ve Araç Seçimi Gerekçeleri", "9.2. DevOps Pipeline", None),
    ("10. Sonuç ve Kaynakça", "10.1. Sonuç", None),
]

page_texts = [p.get_text() for p in doc]
updated_html = html_content
for toc_label, needle, fixed_pg in toc_markers:
    found_pg = fixed_pg
    if found_pg is None and needle:
        for pno in range(2, len(page_texts)):
            if needle in page_texts[pno]:
                found_pg = pno + 1
                break
    if found_pg is not None:
        esc = re.escape(toc_label)
        updated_html = re.sub(
            rf"(<span>{esc}</span><span>)\d+(</span>)",
            rf"\g<1>{found_pg}\g<2>",
            updated_html,
            count=1,
        )

doc.close()

# Pass 2: Render final PDF with 100% exact TOC page numbers
render_pdf(updated_html)
doc2 = fitz.open(pdf_path)
print(f"OK FINAL PDF: {pdf_path} ({os.path.getsize(pdf_path)//1024} KB) | EXACT PAGES: {len(doc2)}")
for i, p in enumerate(doc2, 1):
    print(f"  Page {i:02d}: {len(p.get_text()):4d} chars")
doc2.close()
