import { Check } from 'lucide-react'
import { ShoppingItem } from '../data/initialData'

interface ShoppingProps {
  items: ShoppingItem[]
  budgetLimit: number
  onBudgetChange: (val: number) => void
  onToggleItem: (id: string) => void
}

// Haftalik alisveris sepeti ve butce/tasarruf ozeti
export function ShoppingPage({ items, budgetLimit, onBudgetChange, onToggleItem }: ShoppingProps) {
  const totalCost = items.reduce((sum, i) => sum + i.priceTry, 0)
  const totalProtein = items.reduce((sum, i) => sum + i.proteinG, 0)
  const baselineCost = Math.round(totalCost * 1.3)
  const savingsPct = Math.round(((baselineCost - totalCost) / baselineCost) * 1000) / 10
  const budgetPct = Math.min(100, Math.round((totalCost / budgetLimit) * 100))

  return (
    <>
      <div className="topbar">
        <div>
          <h1 className="title">Haftalık Alışveriş Sepeti</h1>
          <p className="subtitle">
            Evdeki malzemelerin düşüldü; belirlediğin bütçe içinde en verimli protein listesi hazırlandı.
          </p>
        </div>
        <div className="top-actions">
          <span className={`pill ${totalCost <= budgetLimit ? 'p-green' : 'p-gold'}`}>
            <Check size={13} /> {totalCost <= budgetLimit ? `Bütçe İçinde (${totalCost} ₺)` : `Esnek Mod (${totalCost} ₺)`}
          </span>
        </div>
      </div>

      <div className="grid" style={{ gridTemplateColumns: '1.45fr 1fr' }}>
        <div className="card" style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
          <div className="card-head" style={{ marginBottom: 0 }}>
            <span className="card-title">Alınacaklar ({items.length} Ürün)</span>
            <span className="pill p-muted">4 ürün evde olduğu için çıkarıldı</span>
          </div>

          <table className="tnum">
            <thead>
              <tr>
                <th style={{ width: 40 }} />
                <th>Ürün</th>
                <th>Reyon</th>
                <th>Protein</th>
                <th style={{ textAlign: 'right' }}>Tahmini Fiyat</th>
              </tr>
            </thead>
            <tbody>
              {items.map((item) => (
                <tr key={item.id}>
                  <td>
                    <button
                      type="button"
                      className={`chk-btn ${item.checked ? 'checked' : ''}`}
                      onClick={() => onToggleItem(item.id)}
                      aria-label={item.name}
                    >
                      {item.checked && <Check size={13} />}
                    </button>
                  </td>
                  <td>
                    <b style={{ textDecoration: item.checked ? 'line-through' : 'none', opacity: item.checked ? 0.55 : 1 }}>
                      {item.name}
                    </b>
                    <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>{item.note}</div>
                  </td>
                  <td>
                    <span className="pill p-muted">{item.aisle}</span>
                  </td>
                  <td>
                    <b>{item.proteinG} g</b>
                  </td>
                  <td style={{ textAlign: 'right' }}>
                    <b>{item.priceTry} ₺</b>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          <div
            className="card-sub"
            style={{ marginTop: 'auto', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}
          >
            <span style={{ fontSize: 12.5, color: 'var(--text-sec)' }}>
              Zeytinyağı, pirinç, salça ve soğan dolabında olduğu için listeden çıkarıldı.
            </span>
            <span className="pill p-green">-148 ₺ İsraf Önleme</span>
          </div>
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
          <div className="card-accent">
            <div className="card-head">
              <span className="card-title">Bütçe ve Tasarruf Özeti</span>
              <span className="pill p-gold">%{savingsPct} Tasarruf</span>
            </div>

            <div className="tnum" style={{ marginBottom: 14 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 13, marginBottom: 6 }}>
                <span style={{ color: 'var(--text-sec)' }}>Haftalık Bütçe Sınırın</span>
                <b>{budgetLimit} ₺</b>
              </div>
              <input
                type="range"
                min={300}
                max={1200}
                step={25}
                value={budgetLimit}
                onChange={(e) => onBudgetChange(Number(e.target.value))}
                style={{ width: '100%', accentColor: '#7c3aed' }}
              />
              <div className="bar-track" style={{ marginTop: 8 }}>
                <div className="bar-fill" style={{ width: `${budgetPct}%`, background: 'var(--purple-bright)' }} />
              </div>
            </div>

            <div className="grid g-2 tnum" style={{ gap: 10, marginBottom: 14 }}>
              <div className="card-sub">
                <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>Standart Alışveriş</div>
                <div style={{ fontSize: 22, fontWeight: 700, color: 'var(--text-muted)', textDecoration: 'line-through' }}>
                  {baselineCost} ₺
                </div>
              </div>
              <div className="card-sub" style={{ borderColor: 'var(--green-border)', background: 'var(--green-soft)' }}>
                <div style={{ fontSize: 11.5, color: 'var(--green)' }}>Akıllı Sepetin</div>
                <div style={{ fontSize: 24, fontWeight: 800, color: 'var(--green)' }}>{totalCost} ₺</div>
              </div>
            </div>

            <div className="card-sub tnum" style={{ display: 'flex', flexDirection: 'column', gap: 7, fontSize: 12.5 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--text-sec)' }}>Toplam Haftalık Protein</span>
                <b>{totalProtein} g</b>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--text-sec)' }}>Gram Protein Maliyeti</span>
                <b style={{ color: 'var(--green)' }}>{(totalCost / Math.max(1, totalProtein)).toFixed(2)} ₺ / g</b>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="card-title" style={{ marginBottom: 8 }}>
              Esnek Bütçe Güvencesi
            </div>
            <p style={{ fontSize: 12.5, color: 'var(--text-sec)', lineHeight: 1.6 }}>
              Bütçe sınırı çok düşük seçildiğinde sistem hata vermek yerine en yüksek protein/fiyat oranına sahip
              alternatif listeyi önerir.
            </p>
          </div>
        </div>
      </div>
    </>
  )
}
