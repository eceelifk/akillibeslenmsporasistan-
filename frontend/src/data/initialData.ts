// Baslangic ornek verileri (Bahar doneminde Spring Boot API'den cekilecek)

export interface ExerciseItem {
  id: string
  name: string
  muscle: string
  equipment: string
  sets: number
  reps: number
  weightKg: number
  completed: boolean
  imgStart: string
  imgPeak: string
  steps: string[]
  substitutes: { name: string; equipment: string; matchPct: number; note: string }[]
}

export interface RecipeCard {
  id: string
  title: string
  category: string
  cookMin: number
  kcal: number
  protein: number
  difficulty: string
  matchPct: number
  image: string
  ingredients: string[]
  allergens: string[]
}

export interface ShoppingItem {
  id: string
  name: string
  note: string
  aisle: string
  proteinG: number
  priceTry: number
  checked: boolean
}

export interface SupplementItem {
  id: string
  name: string
  dosage: string
  detail: string
  proteinG: number
  waterBonusMl: number
  taken: boolean
  activeToday: boolean
  outOfStock?: boolean
}

export interface MealLog {
  id: string
  title: string
  meta: string
  kcal: number
  proteinG: number
  isWorkout?: boolean
}

export const INITIAL_EXERCISES: ExerciseItem[] = [
  {
    id: 'bench-press',
    name: 'Barbell Bench Press',
    muscle: 'Göğüs • Yardımcı: Ön Omuz, Arka Kol',
    equipment: 'Barbell',
    sets: 4,
    reps: 8,
    weightKg: 55,
    completed: false,
    imgStart: '/assets/ex_bench_0.jpg',
    imgPeak: '/assets/ex_bench_1.jpg',
    steps: [
      'Sehpaya sırt üstü uzan, kürek kemiklerini hafifçe geri sık ve barı omuz genişliğinin biraz dışında kavra.',
      'Nefes alarak barı 2 saniyede kontrollü biçimde göğüs ortasına indir; dirsekleri ~45° açıda tut.',
      'Nefes vererek barı güçlü ama kontrollü biçimde başlangıç noktasına it.',
    ],
    substitutes: [
      { name: 'Flat Dumbbell Bench Press', equipment: 'Dambıl', matchPct: 96, note: 'Önerilen: 22,5 kg × 2' },
      { name: 'Machine Chest Press', equipment: 'Makine', matchPct: 92, note: 'Kontrollü eklem yükü' },
      { name: 'Ağırlıklı Şınav', equipment: 'Vücut Ağırlığı', matchPct: 87, note: 'Evde ekipmansız' },
    ],
  },
  {
    id: 'incline-db',
    name: 'Incline Dumbbell Press',
    muscle: 'Üst Göğüs • Yardımcı: Ön Omuz',
    equipment: 'Dambıl',
    sets: 3,
    reps: 10,
    weightKg: 40,
    completed: true,
    imgStart: '/assets/ex_incline_0.jpg',
    imgPeak: '/assets/ex_incline_0.jpg',
    steps: [
      'Sehpayı 30° eğime al, dambılları göğüs hizasında kontrollü şekilde konumlandır.',
      'Dirsekleri hafifçe içe alarak yukarı doğru it ve tepe noktada göğsü sık.',
      'Yavaşça başlangıç pozisyonuna dön.',
    ],
    substitutes: [
      { name: 'Incline Machine Press', equipment: 'Makine', matchPct: 94, note: 'Sabit hat' },
      { name: 'Ayaklar Yüksekte Şınav', equipment: 'Vücut Ağırlığı', matchPct: 84, note: 'Ev ortamı' },
    ],
  },
  {
    id: 'lat-pulldown',
    name: 'Wide-Grip Lat Pulldown',
    muscle: 'Sırt • Yardımcı: Biceps',
    equipment: 'Kablo',
    sets: 4,
    reps: 10,
    weightKg: 45,
    completed: true,
    imgStart: '/assets/ex_lat_0.jpg',
    imgPeak: '/assets/ex_lat_0.jpg',
    steps: [
      'Diz pedini sabitle, barı omuz genişliğinden biraz geniş şekilde kavra.',
      'Göğsünü hafifçe yukarı açarak barı üst göğse doğru çek, omuzlarını aşağıda tut.',
      'Kontrollü biçimde kolları yukarı uzat.',
    ],
    substitutes: [
      { name: 'Destekli Barfiks', equipment: 'Makine', matchPct: 95, note: 'Aynı dikey çekiş' },
      { name: 'Dambıl Row', equipment: 'Dambıl', matchPct: 86, note: 'Alternatif sırt' },
    ],
  },
  {
    id: 'shoulder-press',
    name: 'Dumbbell Shoulder Press',
    muscle: 'Omuz • Yardımcı: Arka Kol',
    equipment: 'Dambıl',
    sets: 3,
    reps: 10,
    weightKg: 28,
    completed: false,
    imgStart: '/assets/ex_ohp_0.jpg',
    imgPeak: '/assets/ex_ohp_0.jpg',
    steps: [
      'Dik sehpaya sırtını yasla, dambılları kulak hizasında avuçlar öne bakacak şekilde tut.',
      'Belini bozmadan dambılları baş üstüne doğru it.',
      'Kontrollü şekilde başlangıç hizasına indir.',
    ],
    substitutes: [
      { name: 'Shoulder Press Makinesi', equipment: 'Makine', matchPct: 93, note: 'Dengeli itiş' },
      { name: 'Pike Push-Up', equipment: 'Vücut Ağırlığı', matchPct: 82, note: 'Ekipmansız' },
    ],
  },
]

export const INITIAL_RECIPES: RecipeCard[] = [
  {
    id: 'TR-0418',
    title: 'Tavuklu Sebzeli Sote & Pirinç Pilavı',
    category: 'Ana Yemek',
    cookMin: 25,
    kcal: 540,
    protein: 44,
    difficulty: 'Kolay',
    matchPct: 94,
    image: '/assets/food_tavuk_sote.png',
    ingredients: ['tavuk göğsü', 'soğan', 'yeşil biber', 'domates', 'sarımsak', 'zeytinyağı', 'salça', 'kekik'],
    allergens: [],
  },
  {
    id: 'TR-1102',
    title: 'Fırında Sebzeli Tavuk Güveç',
    category: 'Ana Yemek',
    cookMin: 30,
    kcal: 485,
    protein: 41,
    difficulty: 'Orta',
    matchPct: 89,
    image: '/assets/food_tavuk_guvec.png',
    ingredients: ['tavuk göğsü', 'soğan', 'domates', 'yeşil biber', 'sarımsak', 'zeytinyağı', 'patates', 'mantar'],
    allergens: [],
  },
  {
    id: 'TR-2204',
    title: 'Domatesli Biberli Protein Menemen',
    category: 'Kahvaltı',
    cookMin: 12,
    kcal: 390,
    protein: 26,
    difficulty: 'Kolay',
    matchPct: 86,
    image: '/assets/food_menemen.png',
    ingredients: ['yumurta', 'domates', 'yeşil biber', 'zeytinyağı'],
    allergens: ['yumurta'],
  },
]

export const INITIAL_SHOPPING: ShoppingItem[] = [
  { id: 's1', name: 'Tavuk Göğsü Fileto (1 kg)', note: 'En verimli protein seçimi', aisle: 'Kasap', proteinG: 230, priceTry: 185, checked: false },
  { id: 's2', name: 'Kırmızı Mercimek (1 kg)', note: 'Bitkisel protein ve lif', aisle: 'Bakliyat', proteinG: 240, priceTry: 58, checked: false },
  { id: 's3', name: 'Yulaf Ezmesi (1 kg)', note: 'Haftalık kahvaltı için', aisle: 'Kuru Gıda', proteinG: 130, priceTry: 64, checked: false },
  { id: 's4', name: "Köy Yumurtası (15'li)", note: 'Evdeki 6 adet düşüldü', aisle: 'Kahvaltılık', proteinG: 95, priceTry: 75, checked: false },
  { id: 's5', name: 'Ispanak & Mantar (750 g)', note: 'Taze sebze', aisle: 'Manav', proteinG: 22, priceTry: 68, checked: true },
  { id: 's6', name: 'Patates & Mevsim Yeşilliği', note: 'Taze sebze', aisle: 'Manav', proteinG: 14, priceTry: 42, checked: true },
]

export const INITIAL_SUPPLEMENTS: SupplementItem[] = [
  { id: 'sup1', name: 'Whey Protein İzole', dosage: '1 Ölçek (30 g)', detail: 'Protein sayacına +25 g otomatik eklenir', proteinG: 25, waterBonusMl: 0, taken: true, activeToday: true },
  { id: 'sup2', name: 'Kreatin Monohidrat', dosage: '5 g (18 Gün Seri)', detail: 'Alındığında günlük su hedefine +500 ml eklenir', proteinG: 0, waterBonusMl: 500, taken: true, activeToday: true },
  { id: 'sup3', name: 'Vitamin D3 + K2', dosage: '2000 IU', detail: 'Akşam yemeğiyle birlikte', proteinG: 0, waterBonusMl: 0, taken: false, activeToday: true },
  { id: 'sup4', name: 'Magnezyum Glisinat', dosage: '400 mg', detail: 'Uyku öncesi toparlanma (23:00)', proteinG: 0, waterBonusMl: 0, taken: false, activeToday: true },
  { id: 'sup5', name: 'Pre-Workout (Kafein + Sitrülin)', dosage: '1 Ölçek', detail: 'Yalnızca ağır bacak günleri • Bugün alınmadı', proteinG: 0, waterBonusMl: 0, taken: false, activeToday: false },
  { id: 'sup6', name: 'Elektrolit & BCAA Karışımı', dosage: '10 g', detail: 'Uzun kardiyo günleri • Bugün kullanılmadı', proteinG: 0, waterBonusMl: 0, taken: false, activeToday: false },
  { id: 'sup7', name: 'Omega-3 Balık Yağı', dosage: '1000 mg', detail: 'Evde stok tükendi • Bugün kullanılmadı', proteinG: 0, waterBonusMl: 0, taken: false, activeToday: false, outOfStock: true },
]

export const INITIAL_LOGS: MealLog[] = [
  { id: 'l1', title: 'Yulaf, 3 Yumurta ve Muz', meta: 'Kahvaltı • 08:30', kcal: 540, proteinG: 32 },
  { id: 'l2', title: 'Mercimek Çorbası & Pirinç Pilavı', meta: 'Öğle Yemeği • 13:15 • Ev tarifi', kcal: 620, proteinG: 24 },
  { id: 'l3', title: 'Üst Vücut A Antrenmanı', meta: '17:45 • Yeni Bench 1RM: 68,3 kg', kcal: 465, proteinG: 0, isWorkout: true },
  { id: 'l4', title: 'Kreatin (5 g) + Whey İzole', meta: 'Takviye • 18:50 • Su hedefi +500 ml', kcal: 118, proteinG: 25 },
  { id: 'l5', title: 'Izgara Tavuk & Bulgur Pilavı', meta: 'Akşam • 20:10', kcal: 662, proteinG: 33 },
]

// Brzycki formulu ile 1RM hesabi
export function calcBrzycki1RM(weightKg: number, reps: number): number {
  if (reps <= 1) return weightKg
  const safeReps = Math.min(reps, 30)
  return Number((weightKg / (1.0278 - 0.0278 * safeReps)).toFixed(1))
}
