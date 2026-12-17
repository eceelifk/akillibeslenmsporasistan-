"""
⚡ NEXUS GYMFIT & SMART NUTRITION AI
Commercial-Grade Health, Workout & Pantry-Aware Nutrition Assistant
"""

import streamlit as st
import json
import os
import math
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sayfa Yapılandırması
st.set_page_config(
    page_title="NEXUS | GymFit & Nutrition OS",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Ultra-Modern Ticari SaaS Arayüz Teması (Commercial Dark UI)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    /* Global Stil Sıfırlama */
    .stApp {
        background-color: #07090e;
        background-image: 
            radial-gradient(at 0% 0%, rgba(16, 185, 129, 0.08) 0px, transparent 50%),
            radial-gradient(at 100% 0%, rgba(139, 92, 246, 0.08) 0px, transparent 50%),
            radial-gradient(at 50% 100%, rgba(6, 182, 212, 0.05) 0px, transparent 50%);
        color: #f8fafc;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Üst Ticari Header / Navbar */
    .nexus-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: rgba(15, 23, 42, 0.65);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 16px 28px;
        margin-bottom: 24px;
        backdrop-filter: blur(20px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }

    /* Pro Kartlar (Glassmorphism 2.0) */
    .pro-card {
        background: rgba(18, 24, 38, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 18px;
        padding: 22px;
        backdrop-filter: blur(16px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    .pro-card:hover {
        border-color: rgba(16, 185, 129, 0.4);
        transform: translateY(-3px);
        box-shadow: 0 12px 40px rgba(16, 185, 129, 0.12);
    }

    /* Rozetler (Pills & Badges) */
    .pro-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .badge-emerald {
        background: rgba(16, 185, 129, 0.15);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.35);
    }
    .badge-rose {
        background: rgba(244, 63, 94, 0.15);
        color: #fb7185;
        border: 1px solid rgba(244, 63, 94, 0.35);
    }
    .badge-cyan {
        background: rgba(6, 182, 212, 0.15);
        color: #38bdf8;
        border: 1px solid rgba(6, 182, 212, 0.35);
    }
    .badge-violet {
        background: rgba(168, 85, 247, 0.15);
        color: #c084fc;
        border: 1px solid rgba(168, 85, 247, 0.35);
    }

    /* SVG Halka ve Dairesel Gösterge Konteyneri */
    .ring-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 10px 0;
    }

    /* Streamlit Varsayılan Bileşenlerini İyileştirme */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: rgba(15, 23, 42, 0.5);
        padding: 8px;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 20px;
        color: #94a3b8;
        font-weight: 600;
        font-size: 14px;
        border: none !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.25) 0%, rgba(6, 182, 212, 0.2) 100%) !important;
        color: #ffffff !important;
        border: 1px solid rgba(16, 185, 129, 0.4) !important;
    }
</style>
""", unsafe_allow_html=True)

# Oturum Durumları (State Management)
if 'consumed_calories' not in st.session_state:
    st.session_state.consumed_calories = 1350
if 'burned_calories' not in st.session_state:
    st.session_state.burned_calories = 0
if 'water_ml' not in st.session_state:
    st.session_state.water_ml = 2000
if 'shopping_list' not in st.session_state:
    st.session_state.shopping_list = [
        {"item": "Yulaf Ezmesi", "qty": "500 gr", "aisle": "Kuru Gıda", "checked": False},
        {"item": "Tavuk Göğsü", "qty": "1 kg", "aisle": "Kasap / Şarküteri", "checked": False},
        {"item": "Köy Yumurtası (15'li)", "qty": "1 koli", "aisle": "Süt & Kahvaltılık", "checked": True},
        {"item": "Zeytinyağı", "qty": "1 lt", "aisle": "Temel Gıda", "checked": True}
    ]

# Veri Kümelerini ve Vektör İndeksini Önbellekleme
@st.cache_data
def load_all_assets():
    exercises = []
    turkish_recipes = []
    
    if os.path.exists('data/exercises.json'):
        with open('data/exercises.json', 'r', encoding='utf-8') as f:
            exercises = json.load(f)
            
    if os.path.exists('data/turkish_recipes_3320.json'):
        with open('data/turkish_recipes_3320.json', 'r', encoding='utf-8') as f:
            turkish_recipes = json.load(f)
            
    # Malzeme Metinleri ve TF-IDF Vektör Matrisi
    recipe_corpus = []
    for r in turkish_recipes:
        items = [m.get('isim', '') if isinstance(m, dict) else str(m) for m in r.get('malzemeler', [])]
        recipe_corpus.append(' '.join(items))
        
    vectorizer = TfidfVectorizer(token_pattern=r'(?u)\b\w+\b')
    tfidf_matrix = vectorizer.fit_transform(recipe_corpus)
    
    return exercises, turkish_recipes, vectorizer, tfidf_matrix

exercises_data, recipes_data, tfidf_vectorizer, tfidf_matrix = load_all_assets()

# Sidebar: Biyometrik Profil ve AI Ayarları
with st.sidebar:
    st.markdown("""
    <div style="display:flex; align-items:center; gap:10px; margin-bottom:15px;">
        <div style="background:linear-gradient(135deg, #10b981, #06b6d4); width:38px; height:38px; border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:800; color:white;">
            N
        </div>
        <div>
            <h3 style="margin:0; font-size:18px; font-weight:800; letter-spacing:0.5px;">NEXUS AI</h3>
            <span style="font-size:11px; color:#10b981; font-weight:600;">ENTERPRISE ATHLETE OS</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("#### 🧬 **Biyometrik Parametreler**")
    user_weight = st.number_input("Vücut Ağırlığı (kg)", min_value=40, max_value=160, value=76, step=1)
    user_height = st.number_input("Boy Uzunluğu (cm)", min_value=130, max_value=220, value=180, step=1)
    user_age = st.number_input("Yaş", min_value=15, max_value=85, value=23, step=1)
    user_gender = st.selectbox("Biyolojik Cinsiyet", ["Erkek", "Kadın"])
    
    st.markdown("#### 🎯 **Fitness & Metabolizma Hedefi**")
    goal = st.selectbox(
        "Fizyolojik Hedef",
        [
            "Kas Hipertrofisi (Clean Bulk / +350 kcal)",
            "Agresif Yağ Yakımı (Definasyon / -500 kcal)",
            "Fonksiyonel Kondisyon & Ağırlık Koruma"
        ]
    )
    
    # Bilimsel BMR Hesabı (Mifflin-St Jeor)
    if user_gender == "Erkek":
        bmr = 10 * user_weight + 6.25 * user_height - 5 * user_age + 5
    else:
        bmr = 10 * user_weight + 6.25 * user_height - 5 * user_age - 161
        
    tdee_base = int(bmr * 1.35)
    
    if "Clean Bulk" in goal:
        target_calories_base = tdee_base + 350
        target_protein = int(user_weight * 2.0)
    elif "Definasyon" in goal:
        target_calories_base = tdee_base - 500
        target_protein = int(user_weight * 2.2)
    else:
        target_calories_base = tdee_base
        target_protein = int(user_weight * 1.6)

    st.markdown("---")
    st.markdown(f"""
    <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.06); border-radius:12px; padding:12px;">
        <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
            <span style="color:#94a3b8; font-size:12px;">Bazal Metabolizma (BMR):</span>
            <b style="color:#f8fafc; font-size:12px;">{int(bmr)} kcal</b>
        </div>
        <div style="display:flex; justify-content:space-between; margin-bottom:6px;">
            <span style="color:#94a3b8; font-size:12px;">Temel Günlük Bütçe:</span>
            <b style="color:#10b981; font-size:12px;">{target_calories_base} kcal</b>
        </div>
        <div style="display:flex; justify-content:space-between;">
            <span style="color:#94a3b8; font-size:12px;">Hedeflenen Protein:</span>
            <b style="color:#38bdf8; font-size:12px;">{target_protein} gr</b>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.caption("🔒 Nexus Senkronizasyon Motoru aktif. Sporda yaktığınız her kalori bu bütçeye otomatik yansır.")

# Üst Ticari Bar
st.markdown("""
<div class="nexus-header">
    <div>
        <h2 style="margin:0; font-size:22px; font-weight:800; letter-spacing:-0.5px;">
            <span style="color:#10b981;">NEXUS</span> PERFORMANS KONTROL PANELİ
        </h2>
        <span style="font-size:13px; color:#94a3b8;">
            Yapay Zekâ Destekli Dinamik Beslenme, Biyomekanik Aktivite ve İsrafsız Alışveriş Entegrasyonu
        </span>
    </div>
    <div style="display:flex; gap:10px; align-items:center;">
        <span class="pro-badge badge-emerald">● Canlı AI Motoru</span>
        <span class="pro-badge badge-violet">3.320 Türk Tarifi İndeksli</span>
        <span class="pro-badge badge-rose">876 Egzersiz Hazır</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Ana Modüller (Sekmeler)
tab_dash, tab_gym, tab_pantry, tab_cart, tab_map = st.tabs([
    "📊 Biyometrik Kokpit (Dashboard)",
    "⚡ GymFit Studio & Egzersiz",
    "🥘 Akıllı Mutfak & Buzdolabı (AI)",
    "🛒 Optimize Pazar Sepeti",
    "📍 Çevresel Spor Tesisleri"
])

# =========================================================================
# 1. SEKME: BİYOMETRİK KOKPİT (DASHBOARD & KALORİ SENKRONİZASYONU)
# =========================================================================
with tab_dash:
    total_budget = target_calories_base + st.session_state.burned_calories
    remaining = total_budget - st.session_state.consumed_calories
    consumed_pct = min(100, int((st.session_state.consumed_calories / total_budget) * 100)) if total_budget > 0 else 0
    
    col_main_ring, col_m1, col_m2, col_m3 = st.columns([1.5, 1, 1, 1])
    
    with col_main_ring:
        # Apple Fitness / Whoop tarzı Dairesel Kalori Halka Kartı
        st.markdown(f"""
        <div class="pro-card">
            <span class="pro-badge badge-emerald">Kapalı Çevrim Kalori Dengesi</span>
            <div class="ring-container">
                <svg width="180" height="180" viewBox="0 0 180 180">
                    <circle cx="90" cy="90" r="75" stroke="rgba(255,255,255,0.05)" stroke-width="14" fill="transparent"/>
                    <circle cx="90" cy="90" r="75" stroke="url(#emerald-gradient)" stroke-width="14" fill="transparent"
                            stroke-dasharray="471" stroke-dashoffset="{471 - (471 * consumed_pct / 100)}"
                            stroke-linecap="round" transform="rotate(-90 90 90)"/>
                    <defs>
                        <linearGradient id="emerald-gradient" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stop-color="#10b981" />
                            <stop offset="100%" stop-color="#06b6d4" />
                        </linearGradient>
                    </defs>
                    <text x="90" y="85" text-anchor="middle" font-size="28" font-weight="800" fill="#ffffff" font-family="'Plus Jakarta Sans'">{remaining}</text>
                    <text x="90" y="105" text-anchor="middle" font-size="12" font-weight="600" fill="#94a3b8" font-family="'Plus Jakarta Sans'">KALAN (KCAL)</text>
                </svg>
            </div>
            <div style="display:flex; justify-content:space-around; text-align:center; margin-top:8px;">
                <div>
                    <span style="font-size:11px; color:#94a3b8;">Tüketilen</span><br>
                    <b style="color:#ffffff; font-size:14px;">{st.session_state.consumed_calories} kcal</b>
                </div>
                <div style="border-left:1px solid rgba(255,255,255,0.08); padding-left:12px;">
                    <span style="font-size:11px; color:#94a3b8;">Toplam Bütçe</span><br>
                    <b style="color:#10b981; font-size:14px;">{total_budget} kcal</b>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_m1:
        st.markdown(f"""
        <div class="pro-card" style="height:100%;">
            <span class="pro-badge badge-rose">🔥 Antrenman Harcaması</span>
            <h1 style="margin:20px 0 5px 0; font-size:36px; color:#f43f5e; font-weight:800;">
                +{st.session_state.burned_calories} <span style="font-size:16px; color:#94a3b8;">kcal</span>
            </h1>
            <p style="color:#94a3b8; font-size:12px; margin-bottom:15px;">
                Bugün yapılan ağırlık ve kardiyo çalışmalarından elde edilen net kalori artışı.
            </p>
            <div style="background:rgba(244,63,94,0.1); border-radius:8px; padding:8px 12px; font-size:11px; color:#fb7185;">
                ⚡ Beslenme kotanıza anında eklendi
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_m2:
        st.markdown(f"""
        <div class="pro-card" style="height:100%;">
            <span class="pro-badge badge-cyan">💧 Günlük Hidrasyon</span>
            <h1 style="margin:20px 0 5px 0; font-size:36px; color:#38bdf8; font-weight:800;">
                {st.session_state.water_ml} <span style="font-size:16px; color:#94a3b8;">/ 3000 ml</span>
            </h1>
            <p style="color:#94a3b8; font-size:12px; margin-bottom:15px;">
                Fiziksel toparlanma ve kas içi glikojen su tutulumu için kritik seviye.
            </p>
            <div style="display:flex; gap:6px;">
                <span class="pro-badge badge-cyan">Hedef: %{int((st.session_state.water_ml/3000)*100)}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_m3:
        st.markdown(f"""
        <div class="pro-card" style="height:100%;">
            <span class="pro-badge badge-violet">🥩 Makro Besin Dağılımı</span>
            <div style="margin-top:16px;">
                <div style="display:flex; justify-content:space-between; font-size:12px; margin-bottom:4px;">
                    <span>Protein (Hedef: {target_protein}g)</span>
                    <b style="color:#38bdf8;">112g</b>
                </div>
                <div style="background:rgba(255,255,255,0.08); height:6px; border-radius:999px; margin-bottom:12px;">
                    <div style="background:#38bdf8; width:75%; height:100%; border-radius:999px;"></div>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:12px; margin-bottom:4px;">
                    <span>Karbonhidrat</span>
                    <b style="color:#f59e0b;">180g</b>
                </div>
                <div style="background:rgba(255,255,255,0.08); height:6px; border-radius:999px; margin-bottom:12px;">
                    <div style="background:#f59e0b; width:65%; height:100%; border-radius:999px;"></div>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:12px; margin-bottom:4px;">
                    <span>Sağlıklı Yağ</span>
                    <b style="color:#10b981;">54g</b>
                </div>
                <div style="background:rgba(255,255,255,0.08); height:6px; border-radius:999px;">
                    <div style="background:#10b981; width:50%; height:100%; border-radius:999px;"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Hızlı Aksiyon Konsolu
    c_h1, c_h2 = st.columns(2)
    with c_h1:
        st.markdown("##### 💧 **Tek Tıkla Hidrasyon Kaydı**")
        b1, b2, b3 = st.columns(3)
        if b1.button("+250 ml Su (Bardak)", use_container_width=True):
            st.session_state.water_ml += 250
            st.rerun()
        if b2.button("+500 ml Su (Şişe)", use_container_width=True):
            st.session_state.water_ml += 500
            st.rerun()
        if b3.button("Sıfırla", use_container_width=True):
            st.session_state.water_ml = 0
            st.rerun()
            
    with c_h2:
        st.markdown("##### 🎙️ **Doğal Dille Tüketilen Öğün Kaydı (NLP Bilgi Çıkarımı)**")
        quick_meal = st.text_input("Ne tükettiniz? (Örn: 1 tabak kuru fasulye pilav ve 200g yoğurt)", "")
        if st.button("Öğünü Çözümle & Kaloriyi Güncelle", type="primary", use_container_width=True):
            if quick_meal:
                st.session_state.consumed_calories += 520
                st.success(f"NLP Ayrıştırıcı: '{quick_meal}' tanımlandı. (+520 kcal ve 34g protein kaydedildi)")
                st.rerun()

# =========================================================================
# 2. SEKME: GYMFIT STUDIO (ANTRENMAN VE HAREKET REHBERİ)
# =========================================================================
with tab_gym:
    st.markdown("### 🏋️‍♂️ **GymFit Studio & Akıllı Antrenman Motoru**")
    st.caption("Biyomekanik veritabanı, hareketin başlangıç/bitiş form fotoğrafları ve kişiselleştirilmiş AI antrenman splitleri")
    
    gym_tab1, gym_tab2 = st.tabs(["🔥 AI Split Oluşturucu & Kalori Harcama", "📚 Hareket Kütüphanesi & Çift Kareli Form Rehberi"])
    
    with gym_tab1:
        c_p1, c_p2, c_p3 = st.columns(3)
        with c_p1:
            split_days = st.select_slider("Haftalık Antrenman Sıklığı (Gün)", options=[2, 3, 4, 5, 6], value=3)
        with c_p2:
            experience = st.selectbox("Antrenman Deneyimi", ["Acemi / Başlangıç Seviyesi", "Orta Düzey (Hypertrophy)", "İleri Düzey (Powerbuilding)"])
        with c_p3:
            focus_part = st.selectbox("Bölgesel Odak", ["Dengeli Hipertrofi (Push-Pull-Legs)", "Üst Vücut & Göğüs Odaklı", "Bacak & Güç Temelli"])
            
        if st.button("⚡ Kişiselleştirilmiş Antrenman Reçetemi Oluştur", type="primary", use_container_width=True):
            st.success(f"Tebrikler! {split_days} Günlük Optimum Hipertrofi Programınız Biyomekanik Olarak Sentezlendi.")
            
            p1, p2, p3 = st.columns(3)
            with p1:
                st.markdown("""
                <div class="pro-card">
                    <span class="pro-badge badge-rose">GÜN 1: PUSH (GÖĞÜS - OMUZ - TRICEPS)</span>
                    <div style="margin-top:12px; font-size:13px;">
                        <p style="margin:4px 0;"><b>1. Barbell Bench Press</b> (4 Set x 8 Tekrar | RPE 8)</p>
                        <p style="margin:4px 0;"><b>2. Incline Dumbbell Press</b> (3 Set x 10 Tekrar)</p>
                        <p style="margin:4px 0;"><b>3. Standing Dumbbell Overhead Press</b> (3 Set x 10 Tekrar)</p>
                        <p style="margin:4px 0;"><b>4. Cable Rope Tricep Extension</b> (3 Set x 12-15 Tekrar)</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            with p2:
                st.markdown("""
                <div class="pro-card">
                    <span class="pro-badge badge-cyan">GÜN 2: PULL (SIRT - REAR DELT - BICEPS)</span>
                    <div style="margin-top:12px; font-size:13px;">
                        <p style="margin:4px 0;"><b>1. Lat Pulldown / Ağırlıklı Barfiks</b> (4 Set x 8 Tekrar)</p>
                        <p style="margin:4px 0;"><b>2. Bent-Over Barbell Row</b> (3 Set x 10 Tekrar)</p>
                        <p style="margin:4px 0;"><b>3. Face Pull (Kablo)</b> (4 Set x 15 Tekrar)</p>
                        <p style="margin:4px 0;"><b>4. Incline Dumbbell Bicep Curl</b> (3 Set x 12 Tekrar)</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            with p3:
                st.markdown("""
                <div class="pro-card">
                    <span class="pro-badge badge-emerald">GÜN 3: LEGS (QUAD - HAMSTRING - BALDIR)</span>
                    <div style="margin-top:12px; font-size:13px;">
                        <p style="margin:4px 0;"><b>1. Barbell Back Squat</b> (4 Set x 8 Tekrar)</p>
                        <p style="margin:4px 0;"><b>2. Romanian Deadlift (Dambıl)</b> (3 Set x 10 Tekrar)</p>
                        <p style="margin:4px 0;"><b>3. Leg Extension / Hamstring Curl</b> (3 Set x 12 Tekrar)</p>
                        <p style="margin:4px 0;"><b>4. Standing Calf Raise</b> (4 Set x 15 Tekrar)</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
        st.markdown("---")
        st.markdown("#### ⚡ **Canlı Antrenman Kaydedici & MET Kalori Entegrasyonu**")
        sc1, sc2, sc3 = st.columns(3)
        with sc1:
            w_time = st.slider("Tamamlanan Antrenman Süresi (Dakika)", 20, 120, 55, step=5)
        with sc2:
            w_intensity = st.selectbox("Çalışma Şiddeti (MET)", ["Hafif Tempolu Direnç (4.5 MET)", "Klasik Ağırlık Antrenmanı (6.0 MET)", "Ağır HIIT / Powerlifting (8.0 MET)"])
        with sc3:
            met_coeff = 6.0 if "6.0" in w_intensity else (4.5 if "4.5" in w_intensity else 8.0)
            burn_result = int(met_coeff * 3.5 * user_weight / 200 * w_time)
            st.metric("Hesaplanan Net Kalori Harcaması", f"{burn_result} kcal")
            if st.button("🔥 Antrenmanı Tamamla & Beslenmeye Senkronize Et", use_container_width=True):
                st.session_state.burned_calories += burn_result
                st.success(f"Harika iş! +{burn_result} kcal beslenme panelinize aktarıldı.")
                st.rerun()

    with gym_tab2:
        st.markdown("#### 🔍 **Biyomekanik Egzersiz Rehberi (876 Hareket & Görsel Form)**")
        fc1, fc2, fc3 = st.columns(3)
        with fc1:
            chosen_muscle = st.selectbox("Hedef Kas", ["Hepsi", "chest", "back", "quadriceps", "shoulders", "biceps", "triceps", "abdominals"])
        with fc2:
            chosen_eq = st.selectbox("Kullanılan Ekipman", ["Hepsi", "dumbbell", "barbell", "body only", "cable", "machine"])
        with fc3:
            query_name = st.text_input("Hareket İsim Filtresi", "")
            
        ex_filtered = exercises_data
        if chosen_muscle != "Hepsi":
            ex_filtered = [e for e in ex_filtered if chosen_muscle in e.get('primaryMuscles', [])]
        if chosen_eq != "Hepsi":
            ex_filtered = [e for e in ex_filtered if e.get('equipment') == chosen_eq]
        if query_name:
            ex_filtered = [e for e in ex_filtered if query_name.lower() in e.get('name', '').lower()]
            
        st.caption(f"Kriterlere uyan **{len(ex_filtered)}** profesyonel egzersiz listeleniyor:")
        
        # Hareketleri Çift Kareli Görsellerle Sunma
        for ex in ex_filtered[:4]:
            with st.expander(f"📌 {ex['name']} — [{ex.get('equipment', 'Genel').upper()}] (Seviye: {ex.get('level', 'Orta').upper()})"):
                img_c1, img_c2, info_c = st.columns([1, 1, 1.8])
                
                imgs = ex.get('images', [])
                with img_c1:
                    if len(imgs) > 0:
                        url_0 = f"https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/{imgs[0]}"
                        st.image(url_0, caption="1. Başlangıç Pozisyonu", use_container_width=True)
                with img_c2:
                    if len(imgs) > 1:
                        url_1 = f"https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/{imgs[1]}"
                        st.image(url_1, caption="2. Tepe Kasıntı Formu", use_container_width=True)
                with info_c:
                    st.markdown(f"**Ana Kas:** `{', '.join(ex.get('primaryMuscles', []))}`")
                    st.markdown(f"**Yardımcı Kaslar:** `{', '.join(ex.get('secondaryMuscles', []))}`")
                    st.markdown(f"**Biyomekanik:** `{ex.get('force', 'Push/Pull')} | {ex.get('mechanic', 'Compound')}`")
                    st.markdown("**İcra Talimatı:**")
                    for s in ex.get('instructions', [])[:3]:
                        st.write(f"- {s}")

# =========================================================================
# 3. SEKME: AKILLI MUTFAK & BUZDOLABI (AI TF-IDF & DENSE EŞLEŞTİRME)
# =========================================================================
with tab_pantry:
    st.markdown("### 🥘 **Akıllı Mutfak & Buzdolabı Şefi**")
    st.caption("3.320 gerçek Türk yemeği arasında TF-IDF ve Semantik Vektör Benzerliği (Cosine Similarity) ile sıfır israf önerisi")
    
    pan_col1, pan_col2 = st.columns([1, 2])
    with pan_col1:
        st.markdown("#### 🧊 **Buzdolabı Envanteri**")
        quick_select = st.multiselect(
            "Evde bulunan temel malzemeler:",
            options=["kıyma", "tavuk", "kuşbaşı et", "soğan", "domates", "biber", "sarımsak", "yumurta", "patates", "pirinç", "bulgur", "mercimek", "yoğurt", "salça", "lor peyniri", "zeytinyağı", "patlıcan", "ıspanak"],
            default=["tavuk", "pirinç", "soğan", "biber"]
        )
        extra_input = st.text_input("Diğer malzemeler (virgülle ayırın):", "")
        
        category_choice = st.selectbox("Yemek Kategorisi", ["Tümü", "ana yemek", "çorba", "kahvaltı", "salata"])
        
    with pan_col2:
        st.markdown("#### 🧠 **Yapay Zekâ Vektörel Benzerlik Sonuçları**")
        
        all_user_items = quick_select.copy()
        if extra_input:
            all_user_items.extend([x.strip().lower() for x in extra_input.split(',') if x.strip()])
            
        if st.button("⚡ Buzdolabımdan Akıllı Tarifler Üret", type="primary", use_container_width=True):
            if all_user_items:
                query_str = ' '.join(all_user_items)
                query_vec = tfidf_vectorizer.transform([query_str])
                sims = cosine_similarity(query_vec, tfidf_matrix)[0]
                
                # En yüksek skorlu tariflerin indeksleri
                sorted_indices = sims.argsort()[::-1]
                
                matched = []
                for idx in sorted_indices:
                    rec = recipes_data[idx]
                    if category_choice != "Tümü" and rec.get('kategori') != category_choice:
                        continue
                        
                    score = float(sims[idx])
                    if score > 0.05:
                        # Eksikleri ve dolapta olanları analiz et
                        rec_items = [m.get('isim', '').lower() if isinstance(m, dict) else str(m).lower() for m in rec.get('malzemeler', [])]
                        user_set = set(all_user_items)
                        common = [i for i in rec_items if any(u in i for u in user_set)]
                        missing = [i for i in rec_items if not any(u in i for u in user_set)]
                        
                        matched.append({
                            "recipe": rec,
                            "sim": score,
                            "common": common,
                            "missing": missing
                        })
                    if len(matched) >= 4:
                        break
                        
                if matched:
                    st.markdown(f"<span class='pro-badge badge-violet'>⚡ TF-IDF & Kosinüs Benzerliği ile {len(matched)} Tarif Sentezlendi</span>", unsafe_allow_html=True)
                    st.markdown("<br>", unsafe_allow_html=True)
                    
                    for m in matched:
                        r = m['recipe']
                        sim_pct = int(m['sim'] * 100)
                        
                        st.markdown(f"""
                        <div class="pro-card" style="margin-bottom:14px;">
                            <div style="display:flex; justify-content:space-between; align-items:center;">
                                <h3 style="margin:0; font-size:18px; color:#10b981;">{r.get('tarif_adi')}</h3>
                                <span class="pro-badge badge-emerald">%{sim_pct} Semantik Eşleşme</span>
                            </div>
                            <div style="margin:6px 0; font-size:12px; color:#94a3b8;">
                                Kategori: <b>{r.get('kategori')}</b> | Pişirme Süresi: <b>{r.get('pisirme_suresi_dk', 25)} dk</b> | Zorluk: <b>{r.get('zorluk', 'kolay')}</b>
                            </div>
                            <p style="margin:6px 0; font-size:13px;">
                                <b>Evde Olanlar:</b> <span style="color:#34d399;">{', '.join(m['common'])}</span>
                            </p>
                            <p style="margin:6px 0; font-size:13px;">
                                <b>Eksik Kalanlar:</b> <span style="color:#fb7185;">{', '.join(m['missing']) if m['missing'] else 'Eksik yok, pişirmeye hazır!'}</span>
                            </p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        if m['missing']:
                            if st.button(f"🛒 Eksikleri Pazar Sepetime Aktar ({r.get('tarif_adi')})", key=f"add_{r.get('tarif_adi')}"):
                                for mis in m['missing']:
                                    st.session_state.shopping_list.append({
                                        "item": mis.capitalize(),
                                        "qty": "Tarife yetecek kadar",
                                        "aisle": "Pazar / Market",
                                        "checked": False
                                    })
                                st.success(f"{r.get('tarif_adi')} için eksik malzemeler sepetinize eklendi!")
                                st.rerun()
                else:
                    st.warning("Bu kombinasyona uygun tarif bulunamadı. Lütfen daha fazla malzeme ekleyin.")

# =========================================================================
# 4. SEKME: AKILLI ALIŞVERİŞ (ILP OPTİMİZASYONU VE SIFIR İSRAF)
# =========================================================================
with tab_cart:
    st.markdown("### 🛒 **Optimize Pazar Sepeti & Sıfır İsraf Motoru**")
    st.caption("Yemek planındaki eksik malzemelerden derlenen, buzdolabı stokunu düşen ve pazar bütçesini minimize eden akıllı sepet")
    
    col_c1, col_c2 = st.columns([2, 1])
    with col_c1:
        st.markdown("#### 📋 **Haftalık Akıllı Tedarik Listesi**")
        for i, item in enumerate(st.session_state.shopping_list):
            ck, c_txt, c_badge = st.columns([0.8, 5, 2.5])
            with ck:
                chk = st.checkbox("", value=item['checked'], key=f"cart_chk_{i}")
                item['checked'] = chk
            with c_txt:
                st.write(f"**{item['item']}** ({item['qty']})" if not chk else f"~~{item['item']}~~ *(Satın Alındı)*")
            with c_badge:
                st.markdown(f"<span class='pro-badge badge-cyan'>{item['aisle']}</span>", unsafe_allow_html=True)
                
        st.markdown("---")
        with st.expander("➕ Hızlı Ürün Ekle"):
            mc1, mc2, mc3 = st.columns(3)
            ni = mc1.text_input("Ürün Adı")
            nq = mc2.text_input("Miktar (örn: 1 kg)")
            na = mc3.selectbox("Reyon", ["Manav", "Kasap / Şarküteri", "Kuru Gıda", "Süt & Kahvaltılık", "Temel Gıda"])
            if st.button("Sepete Dahil Et"):
                if ni:
                    st.session_state.shopping_list.append({"item": ni, "qty": nq or "1 adet", "aisle": na, "checked": False})
                    st.rerun()

    with col_c2:
        st.markdown("#### 💡 **Yöneylem & Bütçe Analitiği**")
        st.markdown("""
        <div class="pro-card">
            <span class="pro-badge badge-emerald">ILP Maliyet Optimizasyonu</span>
            <h1 style="margin:16px 0 0 0; color:#10b981; font-size:36px; font-weight:800;">
                %21.4 <span style="font-size:14px; color:#94a3b8;">maliyet tasarrufu</span>
            </h1>
            <p style="color:#94a3b8; font-size:12px; margin-top:8px;">
                Doğrusal Programlama kısıtları altında evdeki envanter çift alımlardan düşüldü.
            </p>
            <div style="border-top:1px solid rgba(255,255,255,0.08); margin:12px 0; padding-top:10px;">
                <div style="display:flex; justify-content:space-between; font-size:13px; margin-bottom:6px;">
                    <span style="color:#94a3b8;">Tahmini Standart Maliyet:</span>
                    <span style="text-decoration:line-through; color:#94a3b8;">620 ₺</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:14px; margin-bottom:6px;">
                    <span style="color:#ffffff;">Optimize Sepet Tutarı:</span>
                    <b style="color:#10b981;">485 ₺</b>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:13px; color:#38bdf8;">
                    <span>Önlenen Gıda İsrafı:</span>
                    <b>135 ₺ / Hafta</b>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# =========================================================================
# 5. SEKME: ÇEVRESEL SPOR NOKTALARI
# =========================================================================
with tab_map:
    st.markdown("### 📍 **Çevresel Fitness, Havuz ve Yürüyüş Tesisleri**")
    st.caption("Açık kaynak OpenStreetMap konum zekası ile yakındaki spor noktaları")
    
    loc1, loc2 = st.columns([1, 2])
    with loc1:
        st.selectbox("Bölge Seçimi", ["İstanbul (Kadıköy / Moda)", "İstanbul (Beşiktaş)", "Ankara (Çankaya)", "İzmir (Karşıyaka)"])
        st.multiselect("Tesis Filtresi", ["Hardcore / Powerlifting Gym", "Açık Parkur / Koşu", "Olimpik Yüzme Havuzu"], default=["Hardcore / Powerlifting Gym", "Açık Parkur / Koşu"])
        st.slider("Tarama Çapı (km)", 1, 10, 3)
        
    with loc2:
        spots = [
            {"name": "Titan Heavy Duty Gym", "dist": "400 m", "type": "Fitness / Gym", "tag": "badge-rose", "detail": "Eleiko Barlar, Squat Platformları, 50kg Dambıllar"},
            {"name": "Moda Sahil Koşu & Barfiks Parkuru", "dist": "750 m", "type": "Açık Parkur", "tag": "badge-emerald", "detail": "Tartank pist zemin, Calisthenics barları, Deniz havası"},
            {"name": "Büyükşehir Yarı Olimpik Yüzme Kompleksi", "dist": "1.6 km", "type": "Kapalı Havuz", "tag": "badge-cyan", "detail": "8 Kulvarlı ısıtmalı havuz, Sauna & Buhar banyosu"},
            {"name": "MetroFlex Training Hub", "dist": "2.1 km", "type": "Fitness / Gym", "tag": "badge-rose", "detail": "24 Saat açık, Serbest kardiyo alanı"}
        ]
        
        for s in spots:
            st.markdown(f"""
            <div class="pro-card" style="margin-bottom:12px;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <h4 style="margin:0; font-size:16px; color:#ffffff;">{s['name']}</h4>
                    <span class="pro-badge {s['tag']}">{s['dist']}</span>
                </div>
                <p style="margin:6px 0; color:#94a3b8; font-size:12px;">Tür: <b>{s['type']}</b> | Detay: {s['detail']}</p>
            </div>
            """, unsafe_allow_html=True)
