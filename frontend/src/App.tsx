import { useEffect, useState } from 'react'
import { Sidebar, PageKey } from './components/Sidebar'
import { DashboardPage } from './pages/DashboardPage'
import { WorkoutPage } from './pages/WorkoutPage'
import { RecipesPage } from './pages/RecipesPage'
import { ShoppingPage } from './pages/ShoppingPage'
import { SupplementsPage } from './pages/SupplementsPage'
import { ProfilePage } from './pages/ProfilePage'
import {
  INITIAL_EXERCISES,
  INITIAL_RECIPES,
  INITIAL_SHOPPING,
  INITIAL_SUPPLEMENTS,
  INITIAL_LOGS,
} from './data/initialData'

export default function App() {
  const [activePage, setActivePage] = useState<PageKey>('dashboard')

  // Kullanici tercih etmezse otomatik koyu tema ile baslar
  const [theme, setTheme] = useState<'dark' | 'light'>(() => {
    const saved = localStorage.getItem('mova_theme')
    return saved === 'light' ? 'light' : 'dark'
  })

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme)
    localStorage.setItem('mova_theme', theme)
  }, [theme])

  // Biyometrik profil durumlari
  const [heightCm, setHeightCm] = useState(168)
  const [weightKg, setWeightKg] = useState(59.5)
  const [age, setAge] = useState(22)
  const [goal, setGoal] = useState<'bulk' | 'cut' | 'maintain'>('bulk')
  const [allergens, setAllergens] = useState<string[]>(['sut_laktoz', 'kuruyemis'])

  // Mifflin-St Jeor (Kadin) BMR ve TDEE hesabi
  const bmr = Math.round(10 * weightKg + 6.25 * heightCm - 5 * age - 161)
  const tdee = Math.round(bmr * 1.55)
  const baseCalories = goal === 'bulk' ? tdee + 250 : goal === 'cut' ? tdee - 400 : tdee
  const baseProtein = Math.round(weightKg * (goal === 'cut' ? 2.2 : 2.0))

  // Gunluk beslenme, su, egzersiz ve takviye durumlari
  const [burnedCalories, setBurnedCalories] = useState(465)
  const [consumedCalories, setConsumedCalories] = useState(1940)
  const [proteinConsumed, setProteinConsumed] = useState(114)
  const [waterMl, setWaterMl] = useState(2750)
  const [logs, setLogs] = useState(INITIAL_LOGS)
  const [exercises, setExercises] = useState(INITIAL_EXERCISES)
  const [pantry, setPantry] = useState([
    'tavuk göğsü',
    'soğan',
    'yeşil biber',
    'domates',
    'pirinç',
    'zeytinyağı',
    'sarımsak',
    'salça',
    'yumurta',
  ])
  const [shoppingItems, setShoppingItems] = useState(INITIAL_SHOPPING)
  const [budgetLimit, setBudgetLimit] = useState(550)
  const [supplements, setSupplements] = useState(INITIAL_SUPPLEMENTS)

  // Kreatin alindiysa gunluk su hedefine +500 ml otomatik eklenir
  const creatineActive = supplements.some((s) => s.activeToday && s.taken && s.waterBonusMl > 0)
  const waterTargetMl = 3000 + (creatineActive ? 500 : 0)
  const proteinTarget = baseProtein + (burnedCalories > 0 ? 16 : 0)

  const handleQuickMealAdd = (text: string) => {
    const addedKcal = 380
    const addedProtein = 28
    setConsumedCalories((c) => c + addedKcal)
    setProteinConsumed((p) => p + addedProtein)
    setLogs((prev) => [
      {
        id: `meal-${Date.now()}`,
        title: text,
        meta: 'Hızlı Öğün • Şimdi',
        kcal: addedKcal,
        proteinG: addedProtein,
      },
      ...prev,
    ])
  }

  const handleToggleSupplement = (id: string) => {
    setSupplements((prev) =>
      prev.map((s) => {
        if (s.id !== id) return s
        const nextTaken = !s.taken
        if (s.proteinG > 0) {
          setProteinConsumed((p) => Math.max(0, p + (nextTaken ? s.proteinG : -s.proteinG)))
        }
        return { ...s, taken: nextTaken }
      })
    )
  }

  const handleActivateSupplement = (id: string) => {
    setSupplements((prev) => prev.map((s) => (s.id === id ? { ...s, activeToday: true } : s)))
  }

  const handleSubstituteExercise = (exerciseId: string, newName: string, newEquipment: string) => {
    setExercises((prev) =>
      prev.map((ex) => (ex.id === exerciseId ? { ...ex, name: newName, equipment: newEquipment } : ex))
    )
  }

  const handleAddMissingToCart = (missing: string[]) => {
    const additions = missing.map((m, i) => ({
      id: `m-${Date.now()}-${i}`,
      name: m.charAt(0).toUpperCase() + m.slice(1),
      note: 'Tarif eksiğinden eklendi',
      aisle: 'Market',
      proteinG: 5,
      priceTry: 35,
      checked: false,
    }))
    setShoppingItems((prev) => [...additions, ...prev])
    setActivePage('shopping')
  }

  return (
    <div className="mova-shell">
      <Sidebar
        activePage={activePage}
        onNavigate={setActivePage}
        theme={theme}
        onThemeChange={setTheme}
        weightKg={weightKg}
      />
      <main className="main">
        {activePage === 'dashboard' && (
          <DashboardPage
            baseCalories={baseCalories}
            burnedCalories={burnedCalories}
            consumedCalories={consumedCalories}
            proteinConsumed={proteinConsumed}
            proteinTarget={proteinTarget}
            waterMl={waterMl}
            waterTargetMl={waterTargetMl}
            creatineActive={creatineActive}
            logs={logs}
            onAddWater={(ml) => setWaterMl((w) => w + ml)}
            onQuickMealAdd={handleQuickMealAdd}
            onNavigate={setActivePage}
          />
        )}
        {activePage === 'workout' && (
          <WorkoutPage
            exercises={exercises}
            onToggleComplete={(id) =>
              setExercises((prev) => prev.map((e) => (e.id === id ? { ...e, completed: !e.completed } : e)))
            }
            onSubstitute={handleSubstituteExercise}
            onFinishWorkout={() => {
              setBurnedCalories((b) => b + 120)
              setActivePage('dashboard')
            }}
          />
        )}
        {activePage === 'recipes' && (
          <RecipesPage
            recipes={INITIAL_RECIPES}
            pantry={pantry}
            allergens={allergens}
            onAddPantryItem={(item) => setPantry((prev) => (prev.includes(item) ? prev : [...prev, item]))}
            onAddMissingToCart={handleAddMissingToCart}
          />
        )}
        {activePage === 'shopping' && (
          <ShoppingPage
            items={shoppingItems}
            budgetLimit={budgetLimit}
            onBudgetChange={setBudgetLimit}
            onToggleItem={(id) =>
              setShoppingItems((prev) => prev.map((i) => (i.id === id ? { ...i, checked: !i.checked } : i)))
            }
          />
        )}
        {activePage === 'supplements' && (
          <SupplementsPage
            supplements={supplements}
            onToggleTaken={handleToggleSupplement}
            onActivateToday={handleActivateSupplement}
          />
        )}
        {activePage === 'profile' && (
          <ProfilePage
            heightCm={heightCm}
            weightKg={weightKg}
            age={age}
            goal={goal}
            allergens={allergens}
            bmr={bmr}
            tdee={tdee}
            dailyCalories={baseCalories}
            onUpdateBiometrics={(patch) => {
              if (patch.heightCm !== undefined) setHeightCm(patch.heightCm)
              if (patch.weightKg !== undefined) setWeightKg(patch.weightKg)
              if (patch.age !== undefined) setAge(patch.age)
              if (patch.goal !== undefined) setGoal(patch.goal)
            }}
            onToggleAllergen={(code) =>
              setAllergens((prev) => (prev.includes(code) ? prev.filter((c) => c !== code) : [...prev, code]))
            }
          />
        )}
      </main>
    </div>
  )
}
