# Mova — Kişiselleştirilmiş Beslenme, Antrenman ve Akıllı Alışveriş Asistanı

**BLG403 Uygulama Projesi** kapsamında geliştirilen, antrenman takibi, beslenme/takviye yönetimi, kiler envanteri tabanlı tarif önerisi ve bütçe kısıtlı alışveriş planlamasını tek bir sistemde birleştiren karar destek uygulamasıdır.

## Planlanan Teknoloji Mimarisi

- **Front-End:** React 18 + TypeScript + Vite (varsayılan Koyu / Açık tema destekli SPA)
- **Back-End (Bahar Dönemi):** Java 21 + Spring Boot 3.x (Spring Security JWT, Spring Data JPA, Spring AI)
- **Veritabanı:** SQLite (12 ilişkisel tablo) + ChromaDB (`all-MiniLM-L6-v2` vektör arama)
- **Optimizasyon (Bahar Dönemi):** Google OR-Tools (Java CBC) ile Tam Sayılı Doğrusal Programlama (ILP)

## Proje Klasör Yapısı

```text
├── frontend/                  # React 18 + TypeScript arayüz uygulaması
│   ├── public/assets/         # Egzersiz form, yemek ve profil görselleri
│   └── src/
│       ├── components/        # Sol menü ve tema anahtarı
│       ├── data/              # Başlangıç verileri ve 1RM hesap fonksiyonları
│       ├── pages/             # Bugün, Antrenman, Tarifler, Sepet, Takviyeler, Profil
│       └── styles/            # Koyu (varsayılan) ve Açık tema stilleri
├── data/                      # Ham ve temizlenmiş tarif/egzersiz veri setleri
├── scripts/
│   └── preprocess_datasets.py # Eksik/aykırı veri temizliği, alerjen ve MET etiketleme
└── design/
    ├── diagrams/              # Sistem mimarisi, UML, ER, Gantt ve DevOps diyagramları
    └── mockups/               # Arayüz tasarım ekran görüntüleri
```

## Arayüzü Yerelde Çalıştırma

```bash
cd frontend
npm install
npm run dev
```

Uygulama varsayılan olarak `http://localhost:3000` adresinde açılır.

## Veri Ön İşleme

`turkish_recipes_3320.json` ve `exercises.json` dosyalarındaki eksik/aykırı değerleri temizlemek ve alerjen/MET alanlarını üretmek için:

```bash
python scripts/preprocess_datasets.py
```

## Dönem Durumu

- **Güz Dönemi:** Gereksinim analizi, veri temizliği, sistem/veritabanı/UML/DevOps tasarımı ve etkileşimli React arayüz prototipi tamamlandı.
- **Bahar Dönemi:** Java Spring Boot 3.x REST API, SQLite entegrasyonu, ChromaDB RAG tarif motoru, Spring AI doğal dil öğün ayrıştırma ve Google OR-Tools ILP sepet optimizasyonu geliştirilip ön yüze bağlanacaktır.
