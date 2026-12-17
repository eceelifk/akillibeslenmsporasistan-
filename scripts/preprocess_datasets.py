"""
BLG403 - Veri Ön İşleme, Eksik Değer Doldurma (Imputation), Aykırı Değer Temizliği
ve Alerjen / MET Zenginleştirme Betiği.

Girdiler:
  - data/turkish_recipes_3320.json (3.320 yerel Türk tarifi)
  - data/exercises.json (876 biyomekanik egzersiz)

Çıktılar:
  - data/turkish_recipes_cleaned.json
  - data/exercises_cleaned.json
  - data/preprocessing_report.json
"""

import json
import os
import re
from collections import Counter, defaultdict
from statistics import median


ALLERGEN_KEYWORDS = {
    "gluten": [
        "un", "buğday", "makarna", "şehriye", "bulgur", "irmik", "ekmek",
        "galeta", "yufka", "milföy", "erişte", "kuskus", "arpa", "çavdar",
        "bisküvi", "kadayıf", "börek", "lavaş", "tortilla", "tarhana", "mantı"
    ],
    "sut_laktoz": [
        "süt", "yoğurt", "peynir", "tereyağı", "tereyağ", "krema", "kaymak",
        "kaşar", "lor", "labne", "kefir", "ayran", "mozarella", "parmesan",
        "mascarpone", "süzme yoğurt", "beyaz peynir", "tulum", "çökelek"
    ],
    "yumurta": ["yumurta", "yumurtanın"],
    "kuruyemis": [
        "ceviz", "fındık", "badem", "antep fıstığı", "fıstık", "kaju",
        "çam fıstığı", "kestane", "hindistan cevizi"
    ],
    "susam": ["susam", "tahin", "çörek otu"],
    "balik_deniz_urunu": [
        "balık", "somon", "hamsi", "levrek", "çipura", "ton balığı",
        "palamut", "istavrit", "uskumru", "karides", "kalamar", "midye", "alabalık"
    ],
    "soya": ["soya", "tofu", "edamame"]
}

COOKING_METHOD_RULES = [
    ("fırın", ["fırın", "fırında", "fırınla", "derece", "tepsi"]),
    ("haşlama", ["haşla", "kaynat", "tencerede kayn"]),
    ("kızartma", ["kızart", "bol yağda", "kızgın yağ"]),
    ("ızgara", ["ızgara", "mangal", "gril"]),
    ("tava", ["tavada", "sotele", "kavur", "tavaya"]),
    ("tencere", ["tencere", "kısık ateşte", "ocakta"]),
    ("buhar", ["buharda", "benmari"]),
]

NO_COOK_CATEGORIES = {"salata", "içecek", "turşu"}

DEFAULT_SERVINGS_BY_CAT = {
    "ana yemek": 4,
    "çorba": 4,
    "salata": 4,
    "tatlı": 6,
    "kahvaltı": 2,
    "atıştırmalık": 4,
    "içecek": 2,
    "turşu": 8,
}

# Ainsworth et al. (2011) Compendium of Physical Activities - MET değerleri
CATEGORY_MET_MAP = {
    "strength": 6.0,
    "powerlifting": 6.0,
    "olympic weightlifting": 6.0,
    "strongman": 6.5,
    "plyometrics": 8.0,
    "cardio": 7.5,
    "stretching": 2.5,
}


def detect_allergens(ingredients_list):
    found = set()
    joined = " ".join(
        (m.get("isim", "") if isinstance(m, dict) else str(m)).lower()
        for m in ingredients_list
    )
    tokens = set(re.findall(r"[a-zçğıöşü]+", joined))
    for allergen, keywords in ALLERGEN_KEYWORDS.items():
        for kw in keywords:
            if " " in kw:
                if kw in joined:
                    found.add(allergen)
                    break
            else:
                if kw in tokens or (len(kw) >= 5 and kw in joined):
                    found.add(allergen)
                    break
    return sorted(found)


def extract_cooking_time_from_steps(steps):
    text = " ".join(steps).lower()
    # Örn: "25 dakika pişirin", "30-35 dk fırında"
    matches = re.findall(r"(\d{1,3})\s*(?:-\s*\d{1,3}\s*)?(?:dk|dakika)", text)
    valid = [int(m) for m in matches if 2 <= int(m) <= 180]
    if valid:
        return int(median(valid))
    return None


def extract_servings_from_steps(steps):
    text = " ".join(steps).lower()
    m = re.search(r"(\d{1,2})\s*kişilik", text)
    if m:
        val = int(m.group(1))
        if 1 <= val <= 20:
            return val
    return None


def infer_cooking_method(steps, category):
    text = " ".join(steps).lower()
    methods = []
    for method, keywords in COOKING_METHOD_RULES:
        if any(kw in text for kw in keywords):
            methods.append(method)
    if methods:
        return methods[:2]
    if category in NO_COOK_CATEGORIES:
        return ["pişirmeden"]
    return ["tencere"]


def fix_time_outlier(val, max_valid):
    """Saniye cinsinden hatalı kaydedilmiş (örn. 3600 = 60 dk) veya aşırı uç değerleri düzeltir."""
    if val is None:
        return None, False
    if val <= 0:
        return None, True
    if val > max_valid:
        # 600..7200 arası ve 60'a bölünebiliyorsa saniye->dakika birim hatası düzeltmesi
        if 600 <= val <= 10800 and val % 60 == 0:
            converted = val // 60
            if 1 <= converted <= max_valid:
                return int(converted), True
        return int(max_valid), True
    return int(val), False


def clean_turkish_recipes(src_path, dst_path):
    with open(src_path, "r", encoding="utf-8") as f:
        recipes = json.load(f)

    total = len(recipes)
    before_nulls = {
        k: sum(1 for r in recipes if r.get(k) is None or r.get(k) == "" or r.get(k) == [])
        for k in ["porsiyon", "hazirlik_suresi_dk", "pisirme_suresi_dk", "pisirme_yontemi"]
    }

    # 1. Geçiş: Geçerli (aykırı olmayan) değerlerden kategori bazlı medyan hesapla
    haz_by_cat = defaultdict(list)
    pis_by_cat = defaultdict(list)
    por_by_cat = defaultdict(list)

    for r in recipes:
        cat = r.get("kategori", "ana yemek")
        h = r.get("hazirlik_suresi_dk")
        p = r.get("pisirme_suresi_dk")
        s = r.get("porsiyon")
        if h is not None and 1 <= h <= 120:
            haz_by_cat[cat].append(h)
        if p is not None and 1 <= p <= 180:
            pis_by_cat[cat].append(p)
        if s is not None and 1 <= s <= 20:
            por_by_cat[cat].append(s)

    global_haz_med = int(median([v for lst in haz_by_cat.values() for v in lst]))
    global_pis_med = int(median([v for lst in pis_by_cat.values() for v in lst]))

    cat_haz_med = {
        cat: int(median(vals)) if len(vals) >= 5 else global_haz_med
        for cat, vals in haz_by_cat.items()
    }
    cat_pis_med = {
        cat: (0 if cat in NO_COOK_CATEGORIES else (int(median(pis_by_cat[cat])) if len(pis_by_cat[cat]) >= 5 else global_pis_med))
        for cat in DEFAULT_SERVINGS_BY_CAT
    }
    cat_por_med = {
        cat: int(median(por_by_cat[cat])) if len(por_by_cat[cat]) >= 5 else DEFAULT_SERVINGS_BY_CAT.get(cat, 4)
        for cat in DEFAULT_SERVINGS_BY_CAT
    }

    stats = {
        "outliers_fixed": {"hazirlik_suresi_dk": 0, "pisirme_suresi_dk": 0},
        "regex_recovered": {"porsiyon": 0, "pisirme_suresi_dk": 0, "pisirme_yontemi": 0},
        "median_imputed": {"porsiyon": 0, "hazirlik_suresi_dk": 0, "pisirme_suresi_dk": 0, "pisirme_yontemi": 0},
        "allergen_counts": Counter(),
        "category_medians_used": {
            "hazirlik_suresi_dk": cat_haz_med,
            "pisirme_suresi_dk": cat_pis_med,
            "porsiyon": cat_por_med,
        },
    }

    cleaned = []
    for idx, r in enumerate(recipes, start=1):
        rec = dict(r)
        cat = rec.get("kategori", "ana yemek")
        steps = rec.get("yapilis_adimlari") or []
        ings = rec.get("malzemeler") or []
        imputed_fields = []

        # --- Aykırı değer temizliği ---
        h_val, h_out = fix_time_outlier(rec.get("hazirlik_suresi_dk"), 120)
        if h_out:
            stats["outliers_fixed"]["hazirlik_suresi_dk"] += 1
        p_val, p_out = fix_time_outlier(rec.get("pisirme_suresi_dk"), 180)
        if p_out:
            stats["outliers_fixed"]["pisirme_suresi_dk"] += 1

        # --- 1) pisirme_yontemi ---
        if not rec.get("pisirme_yontemi"):
            inferred = infer_cooking_method(steps, cat)
            rec["pisirme_yontemi"] = inferred
            if inferred != ["tencere"] and inferred != ["pişirmeden"]:
                stats["regex_recovered"]["pisirme_yontemi"] += 1
            else:
                stats["median_imputed"]["pisirme_yontemi"] += 1
            imputed_fields.append("pisirme_yontemi")

        # --- 2) porsiyon ---
        if rec.get("porsiyon") is None:
            from_text = extract_servings_from_steps(steps)
            if from_text is not None:
                rec["porsiyon"] = from_text
                stats["regex_recovered"]["porsiyon"] += 1
            else:
                rec["porsiyon"] = cat_por_med.get(cat, 4)
                stats["median_imputed"]["porsiyon"] += 1
            imputed_fields.append("porsiyon")

        # --- 3) pisirme_suresi_dk ---
        if p_val is None:
            if cat in NO_COOK_CATEGORIES or "pişirmeden" in rec["pisirme_yontemi"]:
                p_val = 0
                stats["median_imputed"]["pisirme_suresi_dk"] += 1
            else:
                from_text = extract_cooking_time_from_steps(steps)
                if from_text is not None:
                    p_val = from_text
                    stats["regex_recovered"]["pisirme_suresi_dk"] += 1
                else:
                    p_val = cat_pis_med.get(cat, global_pis_med)
                    stats["median_imputed"]["pisirme_suresi_dk"] += 1
            imputed_fields.append("pisirme_suresi_dk")
        rec["pisirme_suresi_dk"] = int(p_val)

        # --- 4) hazirlik_suresi_dk ---
        if h_val is None:
            base = cat_haz_med.get(cat, global_haz_med)
            # Malzeme ve adım sayısına göre hafif ölçeklendirme (±5 dk)
            complexity_adj = min(10, max(-5, (len(ings) - 7) + (len(steps) - 5)))
            h_val = max(5, min(60, base + complexity_adj))
            stats["median_imputed"]["hazirlik_suresi_dk"] += 1
            imputed_fields.append("hazirlik_suresi_dk")
        rec["hazirlik_suresi_dk"] = int(h_val)

        # --- 5) Zenginleştirme: ID, Toplam Süre, Normalize Malzeme, Alerjenler ---
        rec["id"] = f"TR-{idx:04d}"
        rec["toplam_sure_dk"] = rec["hazirlik_suresi_dk"] + rec["pisirme_suresi_dk"]
        rec["malzeme_listesi_norm"] = sorted({
            (m.get("isim", "") if isinstance(m, dict) else str(m)).strip().lower()
            for m in ings
            if (m.get("isim", "") if isinstance(m, dict) else str(m)).strip()
        })
        allergens = detect_allergens(ings)
        rec["alerjenler"] = allergens
        for al in allergens:
            stats["allergen_counts"][al] += 1

        rec["imputed_fields"] = imputed_fields
        cleaned.append(rec)

    after_nulls = {
        k: sum(1 for r in cleaned if r.get(k) is None or r.get(k) == "" or r.get(k) == [])
        for k in ["porsiyon", "hazirlik_suresi_dk", "pisirme_suresi_dk", "pisirme_yontemi"]
    }

    with open(dst_path, "w", encoding="utf-8") as f:
        json.dump(cleaned, f, ensure_ascii=False, indent=2)

    return {
        "total_records": total,
        "before_nulls": before_nulls,
        "after_nulls": after_nulls,
        "outliers_fixed": stats["outliers_fixed"],
        "regex_recovered": stats["regex_recovered"],
        "median_imputed": stats["median_imputed"],
        "allergen_distribution": dict(stats["allergen_counts"].most_common()),
        "allergen_free_count": sum(1 for r in cleaned if not r["alerjenler"]),
        "category_medians_used": stats["category_medians_used"],
    }


def clean_exercises(src_path, dst_path):
    with open(src_path, "r", encoding="utf-8") as f:
        exercises = json.load(f)

    total = len(exercises)
    before_nulls = {
        k: sum(1 for e in exercises if e.get(k) is None or e.get(k) == "" or e.get(k) == [])
        for k in ["equipment", "force", "mechanic", "instructions"]
    }

    cleaned = []
    for ex in exercises:
        item = dict(ex)
        cat = item.get("category", "strength")
        imputed = []

        if not item.get("equipment"):
            item["equipment"] = "body only"
            imputed.append("equipment")
        if not item.get("force"):
            item["force"] = "static" if cat == "stretching" else "compound_dynamic"
            imputed.append("force")
        if not item.get("mechanic"):
            item["mechanic"] = "isolation" if cat == "stretching" else "compound"
            imputed.append("mechanic")
        if not item.get("instructions"):
            item["instructions"] = [
                f"Perform {item.get('name', 'exercise')} with controlled form targeting {', '.join(item.get('primaryMuscles', []))}."
            ]
            imputed.append("instructions")

        item["met_value"] = CATEGORY_MET_MAP.get(cat, 5.5)
        item["imputed_fields"] = imputed
        cleaned.append(item)

    after_nulls = {
        k: sum(1 for e in cleaned if e.get(k) is None or e.get(k) == "" or e.get(k) == [])
        for k in ["equipment", "force", "mechanic", "instructions"]
    }

    with open(dst_path, "w", encoding="utf-8") as f:
        json.dump(cleaned, f, ensure_ascii=False, indent=2)

    return {
        "total_records": total,
        "before_nulls": before_nulls,
        "after_nulls": after_nulls,
        "met_values_assigned": total,
    }


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    tr_report = clean_turkish_recipes(
        "data/turkish_recipes_3320.json",
        "data/turkish_recipes_cleaned.json",
    )
    ex_report = clean_exercises(
        "data/exercises.json",
        "data/exercises_cleaned.json",
    )
    full_report = {
        "turkish_recipes": tr_report,
        "exercises": ex_report,
    }
    with open("data/preprocessing_report.json", "w", encoding="utf-8") as f:
        json.dump(full_report, f, ensure_ascii=False, indent=2)

    print(json.dumps(full_report, ensure_ascii=False, indent=2))
