"""
BLG403 - Uygulama Projesi (Güz Dönemi Final)
18 Slaytlık Profesyonel 16:9 PowerPoint Sunumu (.pptx) + Konuşma Notları
Tema: Atletik Koyu Obsidyen (#0B0D18) & Kraliyet Moru (#7C3AED / #A855F7) + Temiz Beyaz Diyagram Kartları
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUT_PPTX = os.path.abspath("deliverables/BLG403_Guz_Final_Sunumu.pptx")
os.makedirs(os.path.dirname(OUT_PPTX), exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

# Renk Paleti (Mova Lüks Derin Mor & Mat Karbon)
C_BG_DARK = RGBColor(0x0B, 0x0A, 0x0F)
C_CARD_DARK = RGBColor(0x14, 0x12, 0x1B)
C_BG_LIGHT = RGBColor(0xF8, 0xF7, 0xFC)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_PURPLE_DEEP = RGBColor(0x3B, 0x07, 0x64)     # Deep Royal Plum
C_PURPLE = RGBColor(0x6D, 0x28, 0xD9)          # Rich Matte Purple
C_VIOLET_BRIGHT = RGBColor(0x8B, 0x5C, 0xF6)   # Clean Violet
C_LAVENDER = RGBColor(0xDD, 0xD6, 0xFE)        # Soft Lavender
C_PINK = RGBColor(0xC4, 0xB5, 0xFD)
C_EMERALD = RGBColor(0x34, 0xD3, 0x99)
C_CYAN = RGBColor(0x38, 0xBD, 0xF8)
C_SLATE = RGBColor(0x1E, 0x1B, 0x26)
C_MUTED = RGBColor(0x69, 0x60, 0x7A)
C_MUTED_LIGHT = RGBColor(0x9F, 0x96, 0xB3)


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=1.2, rounded=True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if border_color:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    if rounded and len(sh.adjustments) > 0:
        sh.adjustments[0] = 0.06
    return sh


def add_text(slide, x, y, w, h, text, size=14, bold=False, color=C_SLATE, align=PP_ALIGN.LEFT, font="Segoe UI"):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, size=13, color=C_SLATE, bullet_color=C_PURPLE, spacing=6):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(spacing)
        r0 = p.add_run()
        r0.text = "▸ "
        r0.font.name = "Segoe UI"
        r0.font.size = Pt(size)
        r0.font.bold = True
        r0.font.color.rgb = bullet_color

        if isinstance(item, tuple):
            lead, body = item
            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = "Segoe UI"
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = color
            r2 = p.add_run()
            r2.text = body
            r2.font.name = "Segoe UI"
            r2.font.size = Pt(size)
            r2.font.color.rgb = color
        else:
            r1 = p.add_run()
            r1.text = item
            r1.font.name = "Segoe UI"
            r1.font.size = Pt(size)
            r1.font.color.rgb = color
    return tb


def add_header(slide, title, subtitle, slide_no, dark=False):
    set_bg(slide, C_BG_DARK if dark else C_BG_LIGHT)
    # Top accent bar
    add_rect(slide, 0, 0, 13.333, 0.08, C_VIOLET_BRIGHT if dark else C_PURPLE, rounded=False)
    # Brand badge
    add_rect(slide, 0.55, 0.30, 0.42, 0.42, C_VIOLET_BRIGHT if dark else C_PURPLE_DEEP)
    add_text(slide, 0.55, 0.32, 0.42, 0.38, "M", size=18, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)

    t_col = C_WHITE if dark else C_PURPLE_DEEP
    s_col = C_MUTED_LIGHT if dark else C_MUTED
    add_text(slide, 1.08, 0.24, 10.6, 0.44, title, size=22, bold=True, color=t_col)
    add_text(slide, 1.08, 0.66, 10.6, 0.32, subtitle, size=11.5, color=s_col)

    # Slide number pill
    pill_bg = C_CARD_DARK if dark else RGBColor(0xED, 0xE9, 0xFE)
    pill_tx = C_VIOLET_BRIGHT if dark else C_PURPLE
    add_rect(slide, 12.05, 0.32, 0.80, 0.34, pill_bg, border_color=C_VIOLET_BRIGHT if dark else C_PURPLE, border_pt=1)
    add_text(slide, 12.05, 0.34, 0.80, 0.30, f"{slide_no} / 18", size=10.5, bold=True, color=pill_tx, align=PP_ALIGN.CENTER)

    # Footer
    f_col = C_MUTED_LIGHT if dark else C_MUTED
    add_text(slide, 0.55, 7.12, 8.5, 0.28, "MOVA  •  BLG403 Uygulama Projesi (Güz Final)  •  Elif Kavak (231201024)", size=9, color=f_col)
    add_text(slide, 9.5, 7.12, 3.35, 0.28, "Java Spring Boot 3.x  |  React 18  |  SQLite + ChromaDB", size=9, bold=True, color=C_VIOLET_BRIGHT if dark else C_PURPLE, align=PP_ALIGN.RIGHT)


def add_notes(slide, text):
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text


def add_pic_fit(slide, img_path, x, y, max_w, max_h):
    from PIL import Image
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = min(max_w / iw, max_h / ih)
    w = iw * ratio
    h = ih * ratio
    cx = x + (max_w - w) / 2
    cy = y + (max_h - h) / 2
    slide.shapes.add_picture(img_path, Inches(cx), Inches(cy), width=Inches(w), height=Inches(h))


# ==============================================================================
# SLIDE 1: KAPAK (DARK OBSIDIAN & ROYAL VIOLET)
# ==============================================================================
s1 = prs.slides.add_slide(BLANK)
set_bg(s1, C_BG_DARK)
add_rect(s1, 0, 0, 13.333, 0.14, C_VIOLET_BRIGHT, rounded=False)
add_rect(s1, 0.75, 0.85, 0.85, 0.85, C_VIOLET_BRIGHT)
add_text(s1, 0.75, 0.90, 0.85, 0.75, "M", size=38, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
add_text(s1, 1.80, 0.92, 6.0, 0.40, "MOVA", size=22, bold=True, color=C_VIOLET_BRIGHT)
add_text(s1, 1.80, 1.32, 8.0, 0.35, "İSTANBUL RUMELİ ÜNİVERSİTESİ • BİLGİSAYAR MÜHENDİSLİĞİ • BLG403 GÜZ FİNALİ", size=11, bold=True, color=C_MUTED_LIGHT)

add_text(s1, 0.75, 2.25, 11.8, 1.35, "Yapay Zekâ Tabanlı Kişiselleştirilmiş Beslenme,\nEgzersiz ve Akıllı Alışveriş Asistanı", size=34, bold=True, color=C_WHITE)
add_text(s1, 0.75, 3.72, 11.4, 0.65, "Güz Dönemi Analiz, Veri Yönetimi, Sistem Tasarımı, Test ve DevOps Planı Sunumu", size=16, color=C_LAVENDER)

# Tech Pills
pills = ["Java 21 • Spring Boot 3.x", "React 18 • TypeScript", "SQLite + ChromaDB", "Spring AI (RAG & NER)", "Google OR-Tools (ILP)", "Docker & GitHub Actions"]
px = 0.75
for ptxt in pills:
    pw = 1.92
    add_rect(s1, px, 4.58, pw, 0.42, C_CARD_DARK, border_color=C_PURPLE, border_pt=1.3)
    add_text(s1, px, 4.63, pw, 0.32, ptxt, size=10, bold=True, color=C_LAVENDER, align=PP_ALIGN.CENTER)
    px += pw + 0.12

# Bottom info card
add_rect(s1, 0.75, 5.55, 11.83, 1.25, C_CARD_DARK, border_color=C_PURPLE, border_pt=1.2)
add_text(s1, 1.05, 5.75, 3.6, 0.85, "Öğrenci\nElif Kavak (231201024)", size=13, bold=True, color=C_WHITE)
add_text(s1, 4.85, 5.75, 4.2, 0.85, "Danışman Öğretim Üyesi\nAsst. Prof. Dr. Somaiyeh Dehghan", size=13, bold=True, color=C_WHITE)
add_text(s1, 9.25, 5.75, 3.1, 0.85, "Teslim Tarihi\n27 Aralık 2026", size=13, bold=True, color=C_VIOLET_BRIGHT, align=PP_ALIGN.RIGHT)
add_notes(s1, "Merhaba hocam. Bugün BLG403 Uygulama Projesi Güz Dönemi Finali kapsamında, MOVA projesinin gereksinim analizini, gerçek veri temizliği bulgularını, Java Spring Boot ve React tabanlı sistem tasarımını, test ve DevOps planını sunacağım.")

# ==============================================================================
# SLIDE 2: PROBLEM TANIMI & PAZAR BOŞLUĞU
# ==============================================================================
s2 = prs.slides.add_slide(BLANK)
add_header(s2, "Problem Tanımı ve Projenin Motivasyonu", "Mevcut dijital sağlık uygulamalarındaki kopukluk ve çözmeyi hedeflediğimiz 3 temel gerçek dünya problemi", 2)

cards = [
    ("1. Spor ↔ Beslenme Kopukluğu", C_PINK,
     "Fitness uygulamaları set/tekrar tutarken beslenme uygulamaları sabit kalori dayatır. Sporda yakılan 500 kcal ve kas hasarı akşam protein/kalori hedefine anlık yansımaz (Ramesh vd., 2023)."),
    ("2. Plansız Spor & Ekipman Kısıtı", C_PURPLE,
     "Bireyler 1RM ve haftalık hacim artışını (Progresif Aşırı Yükleme) matematiksel izleyemez; salonda alet doluysa veya evde ekipman yoksa doğru alternatif hareketi bulamaz (Kumar & Singh, 2023)."),
    ("3. Kiler İsrafı, Alerjen & Bütçe", C_EMERALD,
     "Evdeki malzemeler planlanamadığı için gıda israfı ve bütçe aşımı yaşanır. Manuel gramaj girişi zahmetlidir (Gupta vd., 2023); kiler düşümlü bütçe optimizasyonu yoktur (Alvarez & Martinez, 2022).")
]
for i, (ct, col, desc) in enumerate(cards):
    cx = 0.55 + i * 4.15
    add_rect(s2, cx, 1.25, 3.92, 3.35, C_WHITE, border_color=col, border_pt=2)
    add_rect(s2, cx, 1.25, 3.92, 0.58, col)
    add_text(s2, cx + 0.14, 1.36, 3.64, 0.40, ct, size=14, bold=True, color=C_WHITE)
    add_text(s2, cx + 0.18, 2.02, 3.56, 2.40, desc, size=12.5, color=C_SLATE)

# Bottom Competitor Comparison Strip
add_rect(s2, 0.55, 4.90, 12.23, 1.92, C_WHITE, border_color=C_PURPLE, border_pt=1.5)
add_text(s2, 0.80, 5.05, 11.7, 0.36, "Pazar Karşılaştırması: Neden Bütünleşik MOVA?", size=14, bold=True, color=C_PURPLE_DEEP)
add_bullets(s2, 0.80, 5.45, 11.7, 1.30, [
    ("MyFitnessPal / FatSecret:", "Geniş besin veritabanı var; ancak kiler tabanlı RAG tarif motoru ve 1RM/progresif aşırı yükleme takibi yok."),
    ("Fitbod / Strong:", "Güçlü antrenman planlayıcısı; ancak beslenme, kalori senkronizasyonu ve akıllı alışveriş modülü hiç yok."),
    ("Mealime / Samsung Food:", "Tarif ve liste oluşturur; ancak spor şiddetine göre kalori/protein revizyonu ve ILP bütçe optimizasyonu yapmaz.")
], size=12)
add_notes(s2, "Piyasadaki uygulamalar üç ayrı adacık gibi çalışıyor. Projemiz bu üç kopuk süreci tek bir kapalı çevrimde birleştirerek hem spor performansını hem mutfak ekonomisini aynı anda optimize ediyor.")

# ==============================================================================
# SLIDE 3: 9 VİZE HEDEFİ & MİMARİ UYUM REVİZYONU
# ==============================================================================
s3 = prs.slides.add_slide(BLANK)
add_header(s3, "Proje Kapsamı, 9 Temel Hedef ve Mimari Revizyon", "Vize raporundaki tüm 9 mühendislik hedefi korunarak BLG403 zorunlu back-end standardına %100 uyum sağlandı", 3)

add_rect(s3, 0.55, 1.22, 7.25, 5.65, C_WHITE, border_color=C_PURPLE, border_pt=1.6)
add_text(s3, 0.78, 1.38, 6.8, 0.38, "Vize Raporundan Korunan 9 Ölçülebilir Hedef (H-1 – H-9)", size=14.5, bold=True, color=C_PURPLE_DEEP)
add_bullets(s3, 0.78, 1.82, 6.85, 4.90, [
    ("H-1 Metabolik Profil & Alerjen Kalkanı:", "Mifflin-St Jeor (%100 tutarlı) + %0 alerjen ihlali."),
    ("H-2 Kişiselleştirilmiş Split & İkame:", "PPL / Upper-Lower / Full Body + alet dolu ikame motoru."),
    ("H-3 Progresif Aşırı Yükleme & 1RM:", "Brzycki 1RM + haftalık kas stres hacmi ve yük artışı."),
    ("H-4 Kiler + ChromaDB RAG Tarif:", "all-MiniLM-L6-v2 ile P@5 ≥ 0.80, NDCG@5 ≥ 0.82."),
    ("H-5 Kapalı Çevrim Kalori/Protein:", "MET + RPE yorgunluk puanı <300 ms bütçeye yansır."),
    ("H-6 Akıllı Supplement Takibi:", "Whey protein sayaca + kreatinde su hedefine +500 ml."),
    ("H-7 Doğal Dil Öğün Kaydı (NER):", "Serbest Türkçe metin → Macro-F1 ≥ 0.85, MAE ≤ 45 kcal."),
    ("H-8 OR-Tools ILP Akıllı Sepet:", "Kiler düşümlü %100 bütçe uyumu, ≥%15–20 tasarruf + B Planı."),
    ("H-9 Hafif Taşınabilir Prototip:", "Docker Compose ile 0 TL bütçeli uçtan uca çalışan sistem.")
], size=11.8, spacing=5)

add_rect(s3, 8.05, 1.22, 4.73, 5.65, C_BG_DARK, border_color=C_VIOLET_BRIGHT, border_pt=1.8)
add_text(s3, 8.30, 1.40, 4.25, 0.42, "Zorunlu Teknoloji Revizyonu", size=15, bold=True, color=C_VIOLET_BRIGHT)
add_text(s3, 8.30, 1.85, 4.25, 0.72, "BLG403 Final Rehberi kuralı gereği ana back-end Java Spring Boot 3.x üzerine taşındı (başka back-end dili yok):", size=11.2, color=C_LAVENDER)
add_bullets(s3, 8.30, 2.68, 4.25, 3.95, [
    ("Back-End:", "Java 21 + Spring Boot 3.x (JWT, JPA, Actuator)"),
    ("Front-End:", "React 18 + TypeScript + Tailwind CSS"),
    ("İlişkisel DB:", "SQLite (12 tablo, hafif yerel yapı korundu)"),
    ("RAG & NLP:", "Spring AI + ChromaDB + ONNX MiniLM"),
    ("ILP Çözücü:", "Google OR-Tools (Java CBC — PuLP karşılığı)"),
    ("Kapsam Dışı:", "Klinik tıbbi tanı, online ödeme, özel sensör yok.")
], size=11.5, color=C_WHITE, bullet_color=C_PINK, spacing=9)
add_notes(s3, "Vize raporunda verdiğimiz 9 sözün tamamı aynen korunmuştur. Final rehberindeki zorunlu back-end kuralına uymak için FastAPI yerine Java Spring Boot 3.x seçtik; RAG ve NLP için Spring AI, ILP için Google OR-Tools Java kullanarak tek back-end dilinde tüm yapay zekâ ve optimizasyon özelliklerini birleştirdik.")

# ==============================================================================
# SLIDE 4: GEREKSİNİM ANALİZİ (FR & NFR)
# ==============================================================================
s4 = prs.slides.add_slide(BLANK)
add_header(s4, "Gereksinim Analizi (FR & Ölçülebilir NFR)", "14 Fonksiyonel Gereksinim (FR-01 – FR-14) ve 8 sayısal doğrulanabilir Kalite Gereksinimi (NFR-01 – NFR-08)", 4)

add_rect(s4, 0.55, 1.22, 6.0, 5.60, C_WHITE, border_color=C_PURPLE, border_pt=1.5)
add_text(s4, 0.78, 1.38, 5.5, 0.36, "Öne Çıkan Fonksiyonel Gereksinimler (FR)", size=14, bold=True, color=C_PURPLE_DEEP)
add_bullets(s4, 0.78, 1.82, 5.55, 4.85, [
    ("FR-01 / FR-02:", "JWT kimlik doğrulama ve Mifflin-St Jeor BMR/TDEE profilleme."),
    ("FR-03 (Güvenlik):", "7 temel alerjen sınıfında %0 ihlalli ön-filtreleme katmanı."),
    ("FR-04 / FR-05:", "Ekipman/seviye bazlı split + tek tıkla Akıllı Egzersiz İkamesi."),
    ("FR-06 / FR-07:", "Brzycki 1RM analitiği ve MET + RPE kapalı çevrim kalori/protein."),
    ("FR-08 / FR-09:", "Kiler stok CRUD ve ChromaDB semantik RAG tarif önerisi."),
    ("FR-10 / FR-11:", "Spring AI NER doğal dil öğün + kreatin (+500ml su) takibi."),
    ("FR-12 / FR-13:", "OR-Tools ILP bütçeli sepet + sıkı bütçede gevşetilmiş kısıt (R3)."),
    ("FR-14:", "7 günlük kalori dengesi, 1RM trendi ve tasarruf analitiği.")
], size=11.8, spacing=7)

add_rect(s4, 6.78, 1.22, 6.0, 5.60, C_WHITE, border_color=C_PINK, border_pt=1.5)
add_text(s4, 7.00, 1.38, 5.5, 0.36, "Sayısal Fonksiyonel Olmayan Gereksinimler (NFR)", size=14, bold=True, color=C_PINK)
kpis = [
    ("≤ 300 ms", "NFR-01: Kapalı çevrim senkron & CRUD p95 yanıt süresi"),
    ("≤ 1.5 sn / 500 ms", "NFR-02: ChromaDB RAG arama & OR-Tools ILP çözüm süresi"),
    ("50 Eşzamanlı", "NFR-03: Docker ortamında < %1 hata ile eşzamanlı kullanıcı"),
    ("JWT + BCrypt", "NFR-04: HS256 oturum, KVKK uyumlu maskeli log & SQLite"),
    ("%0.0 İhlal", "NFR-05: Alerjen Güvenlik Katmanı sıfır tolerans garantisi"),
    ("P@5≥0.80 | F1≥0.85", "NFR-06: RAG, NLP (MAE≤45 kcal) ve ILP (≥%15 tasarruf)"),
    ("≤ 15 sn | SUS≥80", "NFR-07: Tek cümle öğün kaydı & ≤2 tıkta egzersiz ikamesi"),
    ("0 TL / 1 Komut", "NFR-08: docker compose up ile çapraz platform taşınabilirlik")
]
for idx, (val, desc) in enumerate(kpis):
    ry = 1.85 + idx * 0.60
    add_rect(s4, 7.00, ry, 1.68, 0.46, RGBColor(0xF5, 0xF3, 0xFF), border_color=C_PURPLE, border_pt=1)
    add_text(s4, 7.02, ry + 0.08, 1.64, 0.30, val, size=10.5, bold=True, color=C_PURPLE_DEEP, align=PP_ALIGN.CENTER)
    add_text(s4, 8.78, ry + 0.07, 3.85, 0.36, desc, size=10.5, color=C_SLATE)
add_notes(s4, "Gereksinimleri soyut bırakmadık; her birine benzersiz ID, öncelik ve ölçülebilir doğrulama ölçütü atadık. Örneğin 'sistem hızlı olsun' yerine kapalı çevrim senkronu için 300 ms, RAG için 1.5 saniye, ILP için 500 ms hedefi koyduk.")

# ==============================================================================
# SLIDE 5: UML USE CASE DİYAGRAMI
# ==============================================================================
s5 = prs.slides.add_slide(BLANK)
add_header(s5, "UML Kullanım Senaryosu (Use Case) Diyagramı", "14 kullanım senaryosu (UC-01 – UC-14), aktörler ve <<include>> / <<extend>> ilişkileri", 5)
add_pic_fit(s5, "design/diagrams/diag_03_use_case.png", 0.45, 1.08, 12.43, 5.95)
add_notes(s5, "UML Use Case diyagramında birincil aktörümüz Kullanıcı (Sporcu), ikincil sistem aktörlerimiz ise Spring AI/ChromaDB ve OR-Tools/Open Food Facts servisleridir. Profil oluşturma her zaman BMR hesabını include ederken, alet dolu ikamesi ve kreatin +500ml su kuralı extend ilişkisiyle tetiklenir.")

# ==============================================================================
# SLIDE 6: VERİ KAYNAKLARI & GERÇEK VERİ TEMİZLİĞİ SONUÇLARI
# ==============================================================================
s6 = prs.slides.add_slide(BLANK)
add_header(s6, "Veri Kaynakları ve Gerçekleştirilen Veri Temizliği", "scripts/preprocess_datasets.py ile gerçek veri setlerindeki eksik ve aykırı değerler %0'a indirildi", 6)

# Left KPI highlight cards
stats_data = [
    ("3.320 Tarif", "Türkçe Tarifler • %0 Null", C_PURPLE),
    ("613 Kurtarıldı", "Pişirme Süresi Metinden Regex ile", C_EMERALD),
    ("24 Aykırı", "3600 sn → 60 dk Birim Hatası Düzeltildi", C_PINK),
    ("638 Güvenli", "Tamamen Alerjensiz Tarif • 876 MET", C_CYAN),
]
for i, (big, sub, col) in enumerate(stats_data):
    sx = 0.55 + i * 3.10
    add_rect(s6, sx, 1.15, 2.95, 1.02, C_WHITE, border_color=col, border_pt=1.8)
    add_text(s6, sx + 0.14, 1.24, 2.68, 0.44, big, size=20, bold=True, color=col)
    add_text(s6, sx + 0.14, 1.72, 2.68, 0.36, sub, size=10, bold=True, color=C_SLATE)

add_pic_fit(s6, "design/diagrams/diag_04_data_pipeline.png", 0.50, 2.28, 12.33, 4.76)
add_notes(s6, "Veri yönetimini teoride bırakmadık; elimizdeki gerçek turkish_recipes_3320.json ve exercises.json dosyalarını denetledik. Ham veride %98 eksik porsiyon, %54 eksik pişirme süresi ve 3600 dakika gibi 24 saniye/dakika birim hatası bulduk. Yazdığımız ön işleme betiğiyle 613 pişirme süresini yapılış metninden Regex ile kurtardık, kalanları kategori medyanıyla doldurduk, 3.320 tarife 7 sınıfta alerjen etiketi ve 876 egzersize Ainsworth MET katsayısı ekledik. Ayrıca Stratified Group bölme ile veri sızıntısını önledik.")

# ==============================================================================
# SLIDE 7: GENEL SİSTEM MİMARİSİ
# ==============================================================================
s7 = prs.slides.add_slide(BLANK)
add_header(s7, "Genel Sistem Mimarisi (Client–Server & Katmanlı)", "React 18 SPA ↔ HTTPS/JWT REST ↔ Java Spring Boot 3.x ↔ SQLite + ChromaDB + Open Food Facts", 7)
add_pic_fit(s7, "design/diagrams/diag_01_system_architecture.png", 0.45, 1.08, 12.43, 5.95)
add_notes(s7, "Genel mimarimiz Client-Server ve çok katmanlı yapıdadır. React istemcisi JWT korumalı REST JSON üzerinden Java Spring Boot API'sine bağlanır. Spring Boot içinde 4 ana iş servisi yer alır: Beslenme/Senkron, Egzersiz/1RM, Spring AI RAG/NLP ve Google OR-Tools ILP.")

# ==============================================================================
# SLIDE 8: SPRING BOOT KATMAN & PAKET YAPISI
# ==============================================================================
s8 = prs.slides.add_slide(BLANK)
add_header(s8, "Java Spring Boot 3.x Katman ve Paket Yapısı", "Controller → Service → AI/OR-Tools → Repository → Entity katman ayrımı ve Maven paket hiyerarşisi", 8)
add_pic_fit(s8, "design/diagrams/diag_02_springboot_layers.png", 0.45, 1.08, 12.43, 5.95)
add_notes(s8, "Spring Boot paket yapımız sorumlulukların ayrılması ilkesine göre 10 alt pakete bölündü. Bu sayede her iş kuralı ve optimizasyon motoru JUnit 5 ve Mockito ile izole biçimde test edilebilir durumda.")

# ==============================================================================
# SLIDE 9: VERİTABANI TASARIMI (ER DİYAGRAMI)
# ==============================================================================
s9 = prs.slides.add_slide(BLANK)
add_header(s9, "Veritabanı Tasarımı — ER Diyagramı (12 SQLite Tablosu)", "3NF normalizasyon, PK/FK bütünlüğü, KVKK uyumlu yerel SQLite + WAL eşzamanlılık modu", 9)
add_pic_fit(s9, "design/diagrams/diag_05_er_diagram.png", 0.45, 1.08, 12.43, 5.95)
add_notes(s9, "İlişkisel veritabanımızda 12 normalize SQLite tablosu tasarladık. Kullanıcılar profille 1:1, alerjenler, kiler, antrenman oturumları, öğünler, supplementler ve alışveriş listeleriyle 1:N ilişkilidir. Yüksek eşzamanlılıkta SQLite WAL modu kullanılacak, gerekirse Spring Data JPA sayesinde PostgreSQL'e sıfır kod değişikliğiyle geçilebilecektir.")

# ==============================================================================
# SLIDE 10: ARAYÜZ TASARIMI 1/3 — KOKPİT & PROFİL (DARK VIOLET SHOWCASE)
# ==============================================================================
s10 = prs.slides.add_slide(BLANK)
add_header(s10, "Front-End Tasarımı (1/3): Mor Kokpit (Koyu/Açık) & Önce/Sonra Profil", "Mova Derin Olgun Mor & Mat Karbon tasarım dili — Otomatik Koyu + tek tıkla Açık tema ve gelişim galerisi", 10, dark=True)
add_pic_fit(s10, "design/mockups/ui_02_dashboard_cockpit.png", 0.45, 1.15, 7.60, 5.65)
add_pic_fit(s10, "design/mockups/ui_01_onboarding_profile.png", 8.20, 1.15, 4.65, 3.05)
add_rect(s10, 8.20, 4.35, 4.65, 2.45, C_CARD_DARK, border_color=C_VIOLET_BRIGHT, border_pt=1.3)
add_text(s10, 8.40, 4.48, 4.25, 0.34, "Mova Ticari Ürün Tasarımı", size=13, bold=True, color=C_PINK)
add_bullets(s10, 8.40, 4.86, 4.25, 1.85, [
    ("Olgun Mor & Koyu/Açık:", "Varsayılan Koyu (Mor/Mat Karbon) açılır; sol menüden tek tıkla Açık temaya geçilir."),
    ("Önce/Sonra Gelişim:", "Profilde avatar ve cihaz içi şifreli fiziksel gelişim fotoğrafı karşılaştırması."),
    ("Zengin Görsel Dil:", "Gerçek yemek fotoğrafları, çift kareli egzersiz rehberi ve vektör ikonlar.")
], size=10.8, color=C_WHITE, bullet_color=C_VIOLET_BRIGHT, spacing=5)
add_notes(s10, "Mova arayüzünü olgun derin mor ve mat karbon tonlarıyla, neon parlamalardan uzak gerçek bir ticari ürün estetiğiyle tasarladık. Uygulama varsayılan koyu modda açılır ve sol menüden tek tıkla açık moda geçilebilir. Sağ üstte profil fotoğrafı, alerjen kalkanı ve cihazda şifreli saklanan Önce/Sonra gelişim galerisi yer alıyor.")

# ==============================================================================
# SLIDE 11: ARAYÜZ TASARIMI 2/3 — GYMFIT STUDIO & AKILLI İKAME
# ==============================================================================
s11 = prs.slides.add_slide(BLANK)
add_header(s11, "Front-End Tasarımı (2/3): Fotoğraflı Antrenman, 1RM & Program Süreci", "Çift kareli gerçek form rehberi, 1RM eğrisi, 12 haftalık program ilerleme çubuğu ve 'Alet Dolu' ikame", 11, dark=True)
add_pic_fit(s11, "design/mockups/ui_03_gymfit_1rm_substitute.png", 0.55, 1.12, 8.85, 5.82)
add_rect(s11, 9.55, 1.25, 3.30, 5.55, C_CARD_DARK, border_color=C_VIOLET_BRIGHT, border_pt=1.5)
add_text(s11, 9.75, 1.42, 2.90, 0.38, "Antrenman Ekranı Özellikleri", size=14, bold=True, color=C_PINK)
add_bullets(s11, 9.75, 1.90, 2.90, 4.70, [
    ("Fotoğraflı Form Rehberi:", "Her hareketin başlangıç/kasılma çift kareli gerçek fotoğrafı ve 3 adımlı Türkçe talimatı."),
    ("Brzycki 1RM & Hacim:", "6 haftalık kuvvet gelişim eğrisi ve +2,5 kg progresif yükleme önerisi."),
    ("Program İlerleme Çubuğu:", "Başlangıç/bitiş tarihi, tamamlanan hafta (6/12) ve kalan gün takibi."),
    ("Akıllı İkame Motoru:", "Alet doluysa aynı kas grubundan %96 uyumlu alternatif tek tıkla değişir.")
], size=11.0, color=C_WHITE, bullet_color=C_VIOLET_BRIGHT, spacing=9)
add_notes(s11, "GymFit Studio ekranında sporcunun set, tekrar ve ağırlık kayıtları Brzycki formülüyle 1RM grafiğine dönüşür. Salonda alet doluysa sağdaki Akıllı İkame Motoru aynı ana kas grubunu çalıştıran en yakın biyomekanik eşdeğerleri puanlayarak sunar.")

# ==============================================================================
# SLIDE 12: ARAYÜZ TASARIMI 3/3 — RAG MUTFAK, ILP SEPET & SUPPLEMENT
# ==============================================================================
s12 = prs.slides.add_slide(BLANK)
add_header(s12, "Front-End Tasarımı (3/3): Fotoğraflı Tarifler, ILP Sepet & Tikli Takviyeler", "Gerçek yemek fotoğraflı RAG tarifleri, bütçe dostu sepet (%23,1 tasarruf) ve tikli/kullanılmayan takviyeler", 12, dark=True)
add_pic_fit(s12, "design/mockups/ui_04_pantry_rag_recipes.png", 0.45, 1.15, 6.15, 3.85)
add_pic_fit(s12, "design/mockups/ui_05_ilp_shopping_cart.png", 6.75, 1.15, 6.15, 3.85)
add_pic_fit(s12, "design/mockups/ui_06_supplements_analytics.png", 0.45, 5.10, 3.80, 1.92)
add_rect(s12, 4.42, 5.10, 8.48, 1.92, C_CARD_DARK, border_color=C_EMERALD, border_pt=1.4)
add_text(s12, 4.65, 5.22, 8.0, 0.34, "Sıfır İsraf + Bütçe Tasarrufu + Tikli Takviye Yönetimi", size=13.5, bold=True, color=C_EMERALD)
add_bullets(s12, 4.65, 5.60, 8.0, 1.35, [
    ("Fotoğraflı RAG Mutfak:", "Alerjen kalkanından geçen tariflerde yemek görseli, evde olanlar (yeşil) ve eksikler net ayrışır."),
    ("ILP Akıllı Sepet:", "Kiler düşümü + OR-Tools çözücüsüyle 640 ₺ yerine 492 ₺ (%23,1 tasarruf, %100 protein)."),
    ("Tikli + Pasif Takviyeler:", "Bugün alınanlar tiklenir (kreatinde +500 ml su); kullanılmayanlar aynı ekranda ayrı listelenir.")
], size=11, color=C_WHITE, bullet_color=C_CYAN, spacing=4)
add_notes(s12, "Akıllı Mutfak ekranında evdeki malzemelere göre ChromaDB RAG sonuçları %0 alerjen güvencesiyle listelenir; tek tıkla eksikler ILP sepetine aktarılır. OR-Tools bütçe tavanı altında en ekonomik proteinli sepeti çözer. Sol altta ise Supplement ve 7 günlük analitik ekranımız yer alıyor.")

# ==============================================================================
# SLIDE 13: SEQUENCE 1 — KAPALI ÇEVRİM SENKRONİZASYON
# ==============================================================================
s13 = prs.slides.add_slide(BLANK)
add_header(s13, "Sistem Etkileşimi (Sequence 1): Kapalı Çevrim Senkronizasyon", "Antrenman tamamlama → Brzycki 1RM & MET hesabı → SQLite kayıt → <300 ms bütçe güncelleme", 13)
add_pic_fit(s13, "design/diagrams/diag_07_sequence_workout_sync.png", 0.45, 1.08, 12.43, 5.95)
add_notes(s13, "Bu sıralama diyagramı, kullanıcının antrenmanı bitirdiği andan itibaren Spring Boot servislerinin @Transactional bütünlüğüyle 1RM ve MET kalori hesabını yapıp ClosedLoopSyncService üzerinden hem kalori hem protein kotasını 300 milisaniyenin altında güncellemesini adım adım göstermektedir.")

# ==============================================================================
# SLIDE 14: SEQUENCE 2 — RAG & OR-TOOLS ILP (B PLANI DAHİL)
# ==============================================================================
s14 = prs.slides.add_slide(BLANK)
add_header(s14, "Sistem Etkileşimi (Sequence 2): RAG Tarif & OR-Tools ILP Sepet", "Alerjen ön-filtreleme, ChromaDB vektör sorgusu ve sıkı bütçede gevşetilmiş kısıt (alt [INFEASIBLE]) B Planı", 14)
add_pic_fit(s14, "design/diagrams/diag_08_sequence_rag_ilp.png", 0.45, 1.08, 12.43, 5.95)
add_notes(s14, "İkinci sıralama diyagramında AllergenGuardService ChromaDB sorgusundan hemen önce sert filtreyi enjekte eder. Ardından kiler stoğu düşülür ve OR-Tools ILP çözülür. Çok dar bütçede çözümsüzlük olursa alt bloğundaki B Planı devreye girip protein kısıtını %10 esneterek sistemin çökmesini engeller.")

# ==============================================================================
# SLIDE 15: UML AKTİVİTE, DURUM VE API TASARIMI ÖZETİ
# ==============================================================================
s15 = prs.slides.add_slide(BLANK)
add_header(s15, "Aktivite, Durum Makineleri ve REST API Özeti", "Doğal dil öğün/kreatin akışı (Activity), oturum/sepet yaşam döngüsü (State) ve 22 REST uç noktası", 15)
add_pic_fit(s15, "design/diagrams/diag_09_activity_nlp_meal.png", 0.45, 1.12, 6.15, 3.70)
add_pic_fit(s15, "design/diagrams/diag_10_state_diagram.png", 6.72, 1.12, 6.15, 3.70)

add_rect(s15, 0.45, 4.96, 12.42, 1.98, C_WHITE, border_color=C_PURPLE, border_pt=1.5)
add_text(s15, 0.70, 5.08, 11.9, 0.34, "22 RESTful API Uç Noktası (/api/v1/*) — JWT Korumalı & RFC 7807 Hata Yönetimli", size=13, bold=True, color=C_PURPLE_DEEP)
add_bullets(s15, 0.70, 5.46, 5.8, 1.40, [
    ("Auth & Profil (5):", "/auth/register, /login, /profile/biometrics, /allergens"),
    ("GymFit & 1RM (6):", "/workouts/split/generate, /exercises/{id}/substitutes, /complete"),
    ("Dashboard & Analitik (2):", "/dashboard/cockpit, /analytics/weekly")
], size=10.8, spacing=4)
add_bullets(s15, 6.70, 5.46, 5.9, 1.40, [
    ("Kiler & RAG (4):", "/pantry/items (CRUD), /recipes/recommend/rag"),
    ("NLP & Supplement (3):", "/meals/nlp, /supplements/log, /hydration/log"),
    ("ILP Sepet (2):", "/shopping/ilp/optimize, /shopping/items/{id}/check")
], size=10.8, spacing=4)
add_notes(s15, "Üst solda NLP öğün kaydı ve kreatin +500ml su karar akışını, üst sağda ise Antrenman Oturumu ve ILP Sepetinin durum geçişlerini görüyoruz. Tüm bu akışlar raporumuzda ayrıntılı girdi/çıktı ve HTTP hata kodlarıyla tanımlanan 22 REST uç noktasıyla destekleniyor.")

# ==============================================================================
# SLIDE 16: TEST VE DEĞERLENDİRME PLANI
# ==============================================================================
s16 = prs.slides.add_slide(BLANK)
add_header(s16, "Test ve Değerlendirme Planı (Verification & Validation)", "4 test katmanı, 20 pozitif/negatif test senaryosu ve bilimsel baseline kıyaslama (Benchmarking) hedefleri", 16)

add_rect(s16, 0.55, 1.18, 5.65, 5.68, C_WHITE, border_color=C_PURPLE, border_pt=1.5)
add_text(s16, 0.78, 1.34, 5.2, 0.36, "4 Katmanlı Test Stratejisi & Hata Takibi", size=14, bold=True, color=C_PURPLE_DEEP)
add_bullets(s16, 0.78, 1.78, 5.2, 4.90, [
    ("Unit Test (JUnit 5 + Mockito / Vitest):", "Mifflin-St Jeor, Brzycki 1RM, alerjen kuralı, kreatin +500ml. Hedef: JaCoCo ≥ %80."),
    ("Integration Test (SpringBootTest / MockMvc):", "JWT güvenliği, SQLite + ChromaDB ve kapalı çevrim senkronu."),
    ("System & Yük (Postman/Playwright/k6):", "22 API sözleşme testi, 6 ekran E2E ve 50 eşzamanlı kullanıcı yük testi."),
    ("Acceptance Test (Validation):", "10 hedef kullanıcıyla görev süresi (≤15 sn öğün) ve SUS anketi (≥80)."),
    ("20 Senaryo (Pozitif + Negatif):", "Örn: TS-02 geçersiz JWT (401), TS-10 tekrar=37 sınır hatası (400), TS-18 50 ₺ bütçede gevşetilmiş ILP."),
    ("Hata Takibi:", "GitHub Issues (P0-Kritik → P3-Düşük) + Trace-ID.")
], size=11.3, spacing=7)

add_rect(s16, 6.45, 1.18, 6.33, 5.68, C_WHITE, border_color=C_EMERALD, border_pt=1.5)
add_text(s16, 6.68, 1.34, 5.85, 0.36, "Benchmarking Kıyaslamaları ve Sayısal Kabul Ölçütleri", size=14, bold=True, color=C_EMERALD)

bench = [
    ("RAG Tarif Önerisi", "Baseline: TF-IDF Kosinüs  vs.  ChromaDB Dense (MiniLM)", "Precision@5 ≥ 0.80  |  NDCG@5 ≥ 0.82  |  %0 Alerjen", C_PURPLE),
    ("NLP Öğün Ayrıştırma", "Baseline: Regex Kural  vs.  Spring AI NER", "Macro-F1 ≥ 0.85  |  MAE ≤ 45 kcal  |  RMSE ≤ 65 kcal", C_CYAN),
    ("ILP Sepet Optimizasyonu", "Baseline: Sezgisel Sepet  vs.  OR-Tools CBC ILP", "%100 Bütçe Uyumu  |  ≥ %15–20 Tasarruf  |  ≤ 500 ms", C_EMERALD),
    ("Kapalı Çevrim & Hata Analizi", "Statik Kota  vs.  Dinamik MET + RPE + Porsiyon Hata Analizi", "Yanıt < 300 ms  |  Formül %100 Tutarlı  |  0 Kritik CVE", C_PINK),
]
for idx, (bt, comp, target, col) in enumerate(bench):
    by = 1.85 + idx * 1.20
    add_rect(s16, 6.68, by, 5.88, 1.05, RGBColor(0xF8, 0xFA, 0xFC), border_color=col, border_pt=1.4)
    add_text(s16, 6.84, by + 0.08, 5.55, 0.30, bt, size=12, bold=True, color=col)
    add_text(s16, 6.84, by + 0.39, 5.55, 0.28, comp, size=10.5, color=C_SLATE)
    add_text(s16, 6.84, by + 0.69, 5.55, 0.28, "Kabul Ölçütü: " + target, size=10.5, bold=True, color=C_PURPLE_DEEP)
add_notes(s16, "Hem Verification hem Validation boyutunu planladık. Raporumuzda 20 adet pozitif ve negatif test senaryosu bulunuyor. Ayrıca Bahar döneminde TF-IDF vs RAG, Kural Tabanlı vs Spring AI NER ve Sezgisel vs OR-Tools ILP kıyaslamalarını bu sayısal kabul ölçütleriyle doğrulayacağız.")

# ==============================================================================
# SLIDE 17: PROJE YÖNETİMİ (GANTT) & DEVOPS PİPELİNE
# ==============================================================================
s17 = prs.slides.add_slide(BLANK)
add_header(s17, "Proje Yönetimi (Gantt) ve DevOps / DevSecOps Planı", "28 haftalık Agile/Scrum takvimi (WP1–WP10) + GitHub Actions, Docker Compose, SonarQube, Prometheus & ELK", 17)
add_pic_fit(s17, "design/diagrams/diag_12_gantt_chart.png", 0.45, 1.12, 6.18, 4.30)
add_pic_fit(s17, "design/diagrams/diag_13_devops_pipeline.png", 6.72, 1.12, 6.18, 4.30)

add_rect(s17, 0.45, 5.52, 12.45, 1.44, C_WHITE, border_color=C_PURPLE, border_pt=1.4)
add_text(s17, 0.70, 5.64, 12.0, 0.32, "DevOps & DevSecOps Kazanımları (Tamamı Ücretsiz / Açık Kaynak — 0 TL)", size=12.5, bold=True, color=C_PURPLE_DEEP)
add_bullets(s17, 0.70, 5.98, 12.0, 0.90, [
    ("Otomasyon & Kalite:", "Her Git push'ta GitHub Actions derleme + JUnit5/Vitest + SonarQube SAST + Trivy CVE taraması çalışır; kritik açıkta CD durur."),
    ("Taşınabilirlik & İzleme:", "Docker Compose (React + Spring Boot + ChromaDB) + ölçekleme için Minikube; Actuator + Prometheus + Grafana + maskeli ELK logları.")
], size=11, spacing=4)
add_notes(s17, "Sol tarafta Güz ve Bahar dönemlerini kapsayan 28 haftalık Gantt şemamız ve 6 kilometre taşımız, sağ tarafta ise GitHub Actions, SonarQube/Trivy, Docker Compose, Minikube ve Prometheus/ELK tabanlı DevOps hattımız yer almaktadır.")

# ==============================================================================
# SLIDE 18: SONUÇ, BAHAR YOL HARİTASI & SORU-CEVAP
# ==============================================================================
s18 = prs.slides.add_slide(BLANK)
set_bg(s18, C_BG_DARK)
add_rect(s18, 0, 0, 13.333, 0.14, C_PURPLE, rounded=False)
add_text(s18, 0.75, 0.85, 11.8, 0.55, "Sonuç ve Bahar Dönemine Hazırlık", size=28, bold=True, color=C_WHITE)
add_text(s18, 0.75, 1.42, 11.8, 0.40, "Güz döneminin tüm analiz, veri temizliği, tasarım, test ve DevOps çıktıları eksiksiz tamamlandı", size=14, color=C_LAVENDER)

summary_boxes = [
    ("✓ %100 Vize + Final Uyumu", "Vizedeki 9 hedefin tamamı korundu; BLG403 zorunlu Java Spring Boot 3.x + React 18 + SQLite mimarisine tam uyum sağlandı.", C_PURPLE),
    ("✓ Doğrulanmış Gerçek Veri", "3.320 Türkçe tarif + 876 egzersiz temizlendi (%0 null, 613 Regex kurtarma, 24 aykırı düzeltme, 7 alerjen sınıfı, 876 MET).", C_EMERALD),
    ("✓ Uygulamaya Hazır Tasarım", "12 SQLite tablosu, 22 REST endpoint, 14 UML/ER/DevOps diyagramı, 6 React ekran tasarımı ve 20 test senaryosu hazır.", C_PINK),
]
for i, (st, sd, col) in enumerate(summary_boxes):
    bx = 0.75 + i * 4.02
    add_rect(s18, bx, 2.15, 3.80, 2.35, C_CARD_DARK, border_color=col, border_pt=1.8)
    add_text(s18, bx + 0.20, 2.35, 3.40, 0.42, st, size=14, bold=True, color=col)
    add_text(s18, bx + 0.20, 2.86, 3.40, 1.50, sd, size=11.8, color=C_WHITE)

add_rect(s18, 0.75, 4.88, 11.83, 1.95, C_CARD_DARK, border_color=C_VIOLET_BRIGHT, border_pt=1.5)
add_text(s18, 1.05, 5.10, 11.2, 0.65, "Dinlediğiniz İçin Teşekkür Ederim — Soru & Cevap", size=24, bold=True, color=C_VIOLET_BRIGHT, align=PP_ALIGN.CENTER)
add_text(s18, 1.05, 5.82, 11.2, 0.40, "Elif Kavak (231201024)  •  İstanbul Rumeli Üniversitesi Bilgisayar Mühendisliği", size=13, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
add_text(s18, 1.05, 6.22, 11.2, 0.35, "GitHub: https://github.com/eceelifk/akillibeslenmsporasistan-.git", size=11.5, color=C_LAVENDER, align=PP_ALIGN.CENTER)
add_notes(s18, "Özetle; tüm mimari kararlarımızı gerekçelendirdik, gerçek veri setlerimizi %0 eksik değer düzeyine getirdik ve Bahar döneminde doğrudan kodlamaya geçebilecek eksiksiz bir tasarım paketi oluşturduk. Dinlediğiniz için teşekkür ederim, sorularınızı yanıtlamaktan mutluluk duyarım.")

prs.save(OUT_PPTX)
print(f"OK PPTX GENERATED: {OUT_PPTX} ({os.path.getsize(OUT_PPTX)//1024} KB)")
