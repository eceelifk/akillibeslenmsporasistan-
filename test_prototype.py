"""
Kişiselleştirilmiş Akıllı Beslenme, Alışveriş ve Aktivite Asistanı
Prototip Test Betiği (Aktivite + Buzdolabı Eşleme + Kalori Senkronizasyonu)
"""

import json
import os
import pandas as pd

def test_exercise_module():
    print("="*60)
    print("1. AKTİVİTE & EGZERSİZ MODÜLÜ TESTİ")
    print("="*60)
    
    with open('data/exercises.json', 'r', encoding='utf-8') as f:
        exercises = json.load(f)
    
    print(f"Toplam Yüklenen Egzersiz Sayısı: {len(exercises)}")
    
    # Test 1: Filtreleme 
    chest_dumbbell = [
        e for e in exercises 
        if 'chest' in e.get('primaryMuscles', []) and e.get('equipment') == 'dumbbell'
    ]
    print(f"\nGöğüs Kası için Dambıl Egzersizleri ({len(chest_dumbbell)} adet bulundu):")
    for ex in chest_dumbbell[:3]:
        img_url = f"https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/exercises/{ex['images'][0]}"
        print(f" - {ex['name']} [{ex['level'].upper()}] (Kuvvet: {ex['force']}, Tip: {ex['mechanic']})")
        print(f"   Fotoğraf Linki: {img_url}")
    
    # Test 2: AI Destekli 3 Günlük Push-Pull-Legs (PPL) Split Önerisi
    print("\n--- AI Antrenman Split Önerisi (3 Günlük - Orta Seviye) ---")
    push_exercises = [e['name'] for e in exercises if e.get('force') == 'push' and ('chest' in e.get('primaryMuscles', []) or 'shoulders' in e.get('primaryMuscles', []))][:3]
    pull_exercises = [e['name'] for e in exercises if e.get('force') == 'pull' and ('back' in e.get('primaryMuscles', []) or 'biceps' in e.get('primaryMuscles', []))][:3]
    legs_exercises = [e['name'] for e in exercises if 'quadriceps' in e.get('primaryMuscles', []) or 'hamstrings' in e.get('primaryMuscles', [])][:3]
    
    print(f"Gün 1 (PUSH / İtiş): {', '.join(push_exercises)}")
    print(f"Gün 2 (PULL / Çekiş): {', '.join(pull_exercises)}")
    print(f"Gün 3 (LEGS / Bacak): {', '.join(legs_exercises)}")
    
    # Test 3: MET Kalori Yakım Hesabı
    # Ağırlık antrenmanı için MET katsayısı yaklaşık 5.5 - 6.0'dır.
    weight_kg = 75
    duration_min = 50
    met_val = 6.0
    burned_calories = int(met_val * 3.5 * weight_kg / 200 * duration_min)
    print(f"\n[Kalori Harcama Simülasyonu]: {weight_kg} kg sporcu, {duration_min} dk antrenman")
    print(f">> Tahmini Harcanan Kalori: {burned_calories} kcal (Beslenme Modülüne aktarılacak!)")
    return burned_calories

def test_nutrition_and_pantry():
    print("\n" + "="*60)
    print("2. BUZDOLABI ENVERTERİ VE YEMEK TARİFİ ÖNERİSİ")
    print("="*60)
    
    with open('data/turkish_recipes.json', 'r', encoding='utf-8') as f:
        turkish_recipes = json.load(f)
        
    print(f"Yüklenen Yerel Türk Tarifleri: {len(turkish_recipes)} adet")
    
    # Kullanıcının dolabındaki malzemeler
    pantry_items = ["yumurta", "domates", "yeşil biber", "zeytinyağı"]
    print(f"\nKullanıcının Buzdolabındaki Malzemeler: {', '.join(pantry_items)}")
    
    # Malzeme Benzerliği (Jaccard / Set Intersection Eşleştirmesi)
    best_match = None
    best_score = 0
    missing_items = []
    
    for recipe in turkish_recipes:
        recipe_ing = set([i.lower() for i in recipe['ingredients']])
        pantry_set = set([i.lower() for i in pantry_items])
        
        common = recipe_ing.intersection(pantry_set)
        match_score = len(common) / len(recipe_ing)
        
        if match_score > best_score:
            best_score = match_score
            best_match = recipe
            missing_items = list(recipe_ing - pantry_set)
            
    print(f"\nEn Uygun Tarif: {best_match['name']}")
    print(f"Eşleşme Oranı: %{best_score * 100:.1f}")
    print(f"Kalori: {best_match['calories_kcal']} kcal | Protein: {best_match['protein_g']}g | Karb: {best_match['carbs_g']}g")
    print(f"Evde Olmayan Eksik Malzemeler: {missing_items}")
    return missing_items

def test_shopping_and_sync(burned_calories, missing_items):
    print("\n" + "="*60)
    print("3. AKILLI ALIŞVERİŞ VE KAPALI ÇEVRİM SENKRONİZASYON")
    print("="*60)
    
    # Alışveriş Listesi
    print(f"Akıllı Alışveriş Sepetine Eklenenler (İsraf Önleme Sonrası):")
    for item in missing_items:
        print(f" [+] {item.capitalize()} (Tahmini porsiyon birim maliyeti optimize ediliyor...)")
        
    # Dinamik Kalori Dengesi
    bmr_base = 1800 # Kullanıcının bazal metabolizması
    target_protein = 140 # gram
    initial_daily_target = bmr_base + 300 # 2100 kcal
    
    updated_daily_target = initial_daily_target + burned_calories
    print(f"\n--- GÜNLÜK KALORİ VE MAKRO ÖZETİ ---")
    print(f"Hedeflenen Temel Kalori: {initial_daily_target} kcal")
    print(f"Antrenmandan Gelen Aktif Harcama: +{burned_calories} kcal")
    print(f"--> GÜNCELLENEN YENİ GÜNLÜK HEDEF: {updated_daily_target} kcal")
    print(f"--> Tavsiye Edilen Protein: {target_protein}g (Kas toparlanması için)")
    print("="*60)

if __name__ == '__main__':
    burned = test_exercise_module()
    missing = test_nutrition_and_pantry()
    test_shopping_and_sync(burned, missing)
