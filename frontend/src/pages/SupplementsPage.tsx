import { Check, Droplets, Plus } from 'lucide-react'
import { SupplementItem } from '../data/initialData'

interface SupplementsProps {
  supplements: SupplementItem[]
  onToggleTaken: (id: string) => void
  onActivateToday: (id: string) => void
}

// Gunluk tikli takviye takibi ve bugun kullanilmayan takviyeler ekrani
export function SupplementsPage({ supplements, onToggleTaken, onActivateToday }: SupplementsProps) {
  const todayList = supplements.filter((s) => s.activeToday)
  const unusedList = supplements.filter((s) => !s.activeToday)
  const doneCount = todayList.filter((s) => s.taken).length
  const creatineOn = todayList.some((s) => s.waterBonusMl > 0 && s.taken)

  return (
    <>
      <div className="topbar">
        <div>
          <h1 className="title">Günlük Takviyeler ve Haftalık İlerleme</h1>
          <p className="subtitle">
            Bugün aldıklarını tek tıkla işaretle; kullanmadığın veya pasif takviyelerini aynı ekranda gör.
          </p>
        </div>
        <div className="top-actions">
          <span className="pill p-blue">
            <Droplets size={14} /> {creatineOn ? 'Kreatin: +500 ml Su Aktif' : 'Kreatin henüz alınmadı'}
          </span>
        </div>
      </div>

      <div className="grid" style={{ gridTemplateColumns: '1.32fr 1fr' }}>
        {/* Bugun alinacak tikli takviyeler */}
        <div className="card">
          <div className="card-head">
            <span className="card-title">Bugünün Takviye Listesi (Tikli Takip)</span>
            <span className="pill p-purple">
              {doneCount} / {todayList.length} Tamamlandı
            </span>
          </div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            {todayList.map((sup) => (
              <div
                key={sup.id}
                className="card-sub"
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'space-between',
                  gap: 12,
                  borderColor: sup.taken ? 'var(--border-accent)' : 'var(--border)',
                  background: sup.taken ? 'var(--purple-soft)' : 'var(--card-sub)',
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                  <button
                    type="button"
                    className={`chk-btn ${sup.taken ? 'checked' : ''}`}
                    onClick={() => onToggleTaken(sup.id)}
                    aria-label={sup.name}
                  >
                    {sup.taken && <Check size={13} />}
                  </button>
                  <div>
                    <div style={{ fontSize: 13.5, fontWeight: 700 }}>
                      {sup.name}{' '}
                      <span style={{ fontWeight: 500, color: 'var(--text-sec)' }}>• {sup.dosage}</span>
                    </div>
                    <div style={{ fontSize: 11.5, color: 'var(--text-sec)', marginTop: 2 }}>{sup.detail}</div>
                  </div>
                </div>
                <span className={`pill ${sup.taken ? 'p-green' : 'p-muted'}`}>
                  {sup.taken ? 'Alındı' : 'Bekliyor'}
                </span>
              </div>
            ))}
          </div>
        </div>

        {/* Ayni ekranda bugun kullanilmayanlar */}
        <div className="card" style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
          <div className="card-head" style={{ marginBottom: 4 }}>
            <span className="card-title">Bugün Kullanılmayanlar</span>
            <span className="pill p-muted">{unusedList.length} Pasif</span>
          </div>
          {unusedList.map((sup) => (
            <div
              key={sup.id}
              className="card-sub"
              style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 10 }}
            >
              <div>
                <div style={{ fontSize: 13, fontWeight: 600 }}>{sup.name}</div>
                <div style={{ fontSize: 11.5, color: 'var(--text-muted)', marginTop: 2 }}>{sup.detail}</div>
              </div>
              {sup.outOfStock ? (
                <span className="pill p-purple">Stok Bitti</span>
              ) : (
                <button
                  type="button"
                  className="btn-secondary"
                  style={{ padding: '5px 10px', fontSize: 11.5 }}
                  onClick={() => onActivateToday(sup.id)}
                >
                  <Plus size={12} /> Bugüne Ekle
                </button>
              )}
            </div>
          ))}
          <p style={{ marginTop: 'auto', fontSize: 11.5, color: 'var(--text-muted)', paddingTop: 8 }}>
            Kullanılmayan takviyeler günlük makro ve su hesabına dahil edilmez.
          </p>
        </div>
      </div>

      {/* Haftalik ozet metrikleri */}
      <div className="grid g-4 tnum">
        <div className="card">
          <div style={{ fontSize: 12, color: 'var(--text-sec)' }}>Haftalık Antrenman Hacmi</div>
          <div style={{ fontSize: 24, fontWeight: 800, marginTop: 6 }}>14.820 kg</div>
          <div style={{ fontSize: 11.5, color: 'var(--purple-text)', marginTop: 4 }}>Geçen haftaya göre +%6,4</div>
        </div>
        <div className="card">
          <div style={{ fontSize: 12, color: 'var(--text-sec)' }}>Mutfak Tasarrufu</div>
          <div style={{ fontSize: 24, fontWeight: 800, color: 'var(--green)', marginTop: 6 }}>148 ₺</div>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)', marginTop: 4 }}>Kiler düşümlü akıllı sepet</div>
        </div>
        <div className="card">
          <div style={{ fontSize: 12, color: 'var(--text-sec)' }}>Ortalama Günlük Protein</div>
          <div style={{ fontSize: 24, fontWeight: 800, marginTop: 6 }}>126 g</div>
          <div style={{ fontSize: 11.5, color: 'var(--green)', marginTop: 4 }}>Hedefin %98&apos;i karşılandı</div>
        </div>
        <div className="card">
          <div style={{ fontSize: 12, color: 'var(--text-sec)' }}>Hidrasyon Ortalaması</div>
          <div style={{ fontSize: 24, fontWeight: 800, color: 'var(--blue)', marginTop: 6 }}>3,42 L / gün</div>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)', marginTop: 4 }}>18 günlük kreatin serisi</div>
        </div>
      </div>
    </>
  )
}
