import { useState } from 'react'
import { ShieldCheck, Clock, ShoppingBag, Plus, Search } from 'lucide-react'
import { RecipeCard } from '../data/initialData'

interface RecipesProps {
  recipes: RecipeCard[]
  pantry: string[]
  allergens: string[]
  onAddPantryItem: (item: string) => void
  onAddMissingToCart: (missing: string[]) => void
}

// Kiler malzemeleriyle eslesen tarifler ve alerjen on-filtresi
export function RecipesPage({
  recipes,
  pantry,
  allergens,
  onAddPantryItem,
  onAddMissingToCart,
}: RecipesProps) {
  const [newItem, setNewItem] = useState('')
  const [category, setCategory] = useState('Tümü')

  const handleAdd = (e: React.FormEvent) => {
    e.preventDefault()
    if (!newItem.trim()) return
    onAddPantryItem(newItem.trim().toLowerCase())
    setNewItem('')
  }

  // Kullanicinin alerjenlerini iceren tarifler guvenlik geregi gosterilmez
  const safeRecipes = recipes.filter((r) => {
    const hasAllergen = r.allergens.some((a) => allergens.includes(a))
    const matchCat = category === 'Tümü' || r.category === category
    return !hasAllergen && matchCat
  })

  return (
    <>
      <div className="topbar">
        <div>
          <h1 className="title">Mutfağım ve Akıllı Tarifler</h1>
          <p className="subtitle">
            Evdeki malzemelerine, kalan makrona ve alerjen kısıtlarına göre seçilmiş Türk mutfağı tarifleri.
          </p>
        </div>
        <div className="top-actions">
          <span className="pill p-green">
            <ShieldCheck size={14} /> Alerjen Koruması Açık
          </span>
        </div>
      </div>

      <div className="grid" style={{ gridTemplateColumns: '0.84fr 1.66fr' }}>
        <div className="card" style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
          <div className="card-head" style={{ marginBottom: 0 }}>
            <span className="card-title">Buzdolabımdakiler</span>
            <span className="pill p-purple">{pantry.length} Malzeme</span>
          </div>

          <form className="input-row" onSubmit={handleAdd}>
            <Search size={15} color="var(--text-muted)" />
            <input
              value={newItem}
              onChange={(e) => setNewItem(e.target.value)}
              placeholder="Malzeme ekle (örn: patates)..."
            />
            <button type="submit" className="btn-secondary" style={{ padding: '5px 10px' }}>
              <Plus size={14} />
            </button>
          </form>

          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 7 }}>
            {pantry.map((item) => (
              <span key={item} className="pill p-muted" style={{ textTransform: 'capitalize' }}>
                {item}
              </span>
            ))}
          </div>

          <div style={{ borderTop: '1px solid var(--border)', paddingTop: 14 }}>
            <div style={{ fontSize: 12, fontWeight: 600, color: 'var(--text-sec)', marginBottom: 8 }}>Kategori</div>
            <div style={{ display: 'flex', gap: 7, flexWrap: 'wrap' }}>
              {['Tümü', 'Ana Yemek', 'Kahvaltı'].map((cat) => (
                <button
                  key={cat}
                  type="button"
                  className={category === cat ? 'btn-primary' : 'btn-secondary'}
                  style={{ padding: '6px 12px', fontSize: 12 }}
                  onClick={() => setCategory(cat)}
                >
                  {cat}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
          {safeRecipes.map((rec) => {
            const inPantry = rec.ingredients.filter((ing) => pantry.some((p) => ing.includes(p) || p.includes(ing)))
            const missing = rec.ingredients.filter((ing) => !inPantry.includes(ing))

            return (
              <div key={rec.id} className="card" style={{ display: 'flex', gap: 18, alignItems: 'stretch' }}>
                <img
                  src={rec.image}
                  alt={rec.title}
                  style={{ width: 174, height: 152, borderRadius: 12, objectFit: 'cover', flexShrink: 0 }}
                />
                <div style={{ flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'space-between', gap: 10 }}>
                  <div>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: 8, flexWrap: 'wrap' }}>
                        <b style={{ fontSize: 16.5 }}>{rec.title}</b>
                        <span className="pill p-green">
                          <ShieldCheck size={12} /> Güvenli
                        </span>
                      </div>
                      <span className="pill p-purple">%{rec.matchPct} Uyumlu</span>
                    </div>
                    <div
                      className="tnum"
                      style={{ fontSize: 12.5, color: 'var(--text-sec)', display: 'flex', gap: 14, marginTop: 4 }}
                    >
                      <span style={{ display: 'inline-flex', alignItems: 'center', gap: 4 }}>
                        <Clock size={13} /> {rec.cookMin} dk
                      </span>
                      <span>{rec.kcal} kcal</span>
                      <b>{rec.protein} g protein</b>
                      <span>{rec.difficulty}</span>
                    </div>
                  </div>

                  <div style={{ display: 'flex', gap: 10, fontSize: 12 }}>
                    <div className="card-sub" style={{ flex: 1, borderColor: 'var(--green-border)' }}>
                      <b style={{ color: 'var(--green)' }}>
                        Evde Var ({inPantry.length}/{rec.ingredients.length}):
                      </b>{' '}
                      {inPantry.join(', ')}
                    </div>
                    <div className="card-sub" style={{ width: 175 }}>
                      <b style={{ color: 'var(--purple-text)' }}>Eksik ({missing.length}):</b>{' '}
                      {missing.length ? missing.join(', ') : 'Eksik yok!'}
                    </div>
                  </div>

                  <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 8 }}>
                    {missing.length > 0 && (
                      <button
                        type="button"
                        className="btn-primary"
                        style={{ padding: '7px 13px', fontSize: 12 }}
                        onClick={() => onAddMissingToCart(missing)}
                      >
                        <ShoppingBag size={13} /> Eksikleri Sepete Ekle
                      </button>
                    )}
                  </div>
                </div>
              </div>
            )
          })}
        </div>
      </div>
    </>
  )
}
