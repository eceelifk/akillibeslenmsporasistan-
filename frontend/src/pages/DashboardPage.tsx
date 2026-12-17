import { useState } from 'react'
import { Flame, Droplets, Mic, ShieldCheck, ArrowRight, Plus } from 'lucide-react'
import { MealLog } from '../data/initialData'
import { PageKey } from '../components/Sidebar'

interface DashboardProps {
  baseCalories: number
  burnedCalories: number
  consumedCalories: number
  proteinConsumed: number
  proteinTarget: number
  waterMl: number
  waterTargetMl: number
  creatineActive: boolean
  logs: MealLog[]
  onAddWater: (ml: number) => void
  onQuickMealAdd: (text: string) => void
  onNavigate: (page: PageKey) => void
}

// Gunluk ozet ekrani: kalori dengesi, antrenman eforu, su takibi ve hizli ogun girisi
export function DashboardPage({
  baseCalories,
  burnedCalories,
  consumedCalories,
  proteinConsumed,
  proteinTarget,
  waterMl,
  waterTargetMl,
  creatineActive,
  logs,
  onAddWater,
  onQuickMealAdd,
  onNavigate,
}: DashboardProps) {
  const [mealText, setMealText] = useState('')
  const totalQuota = baseCalories + burnedCalories
  const remaining = Math.max(0, totalQuota - consumedCalories)
  const pct = Math.min(100, Math.round((consumedCalories / totalQuota) * 100))
  const waterPct = Math.min(100, Math.round((waterMl / waterTargetMl) * 100))
  const proteinPct = Math.min(100, Math.round((proteinConsumed / proteinTarget) * 100))

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (!mealText.trim()) return
    onQuickMealAdd(mealText.trim())
    setMealText('')
  }

  return (
    <>
      <div className="topbar">
        <div>
          <h1 className="title">İyi akşamlar, Elif</h1>
          <p className="subtitle">
            Üst Vücut A tamamlandı, günlük beslenme hedefin antrenman eforuna göre güncellendi.
          </p>
        </div>
        <div className="top-actions">
          <button type="button" className="btn-secondary" onClick={() => onAddWater(250)}>
            <Droplets size={15} /> +250 ml Su
          </button>
          <button type="button" className="btn-primary" onClick={() => onNavigate('recipes')}>
            <Plus size={15} /> Tarif Öner
          </button>
        </div>
      </div>

      {/* Ust ozet kartlari */}
      <div className="grid" style={{ gridTemplateColumns: '1.5fr 1fr 1fr 1.15fr' }}>
        <div className="card-accent" style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
          <svg width="130" height="130" viewBox="0 0 150 150" style={{ flexShrink: 0 }}>
            <circle cx="75" cy="75" r="60" stroke="var(--track)" strokeWidth="11" fill="none" />
            <circle
              cx="75"
              cy="75"
              r="60"
              stroke="var(--purple-bright)"
              strokeWidth="11"
              fill="none"
              strokeDasharray="377"
              strokeDashoffset={377 - (377 * pct) / 100}
              strokeLinecap="round"
              transform="rotate(-90 75 75)"
            />
            <text x="75" y="72" textAnchor="middle" fill="var(--text)" fontSize="24" fontWeight="800">
              {remaining}
            </text>
            <text x="75" y="90" textAnchor="middle" fill="var(--text-muted)" fontSize="11" fontWeight="600">
              kcal kaldı
            </text>
          </svg>
          <div className="tnum" style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 7, fontSize: 13 }}>
            <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--purple-text)', letterSpacing: '0.6px' }}>
              GÜNLÜK KALORİ DENGESİ
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between' }}>
              <span style={{ color: 'var(--text-sec)' }}>Temel Hedef</span>
              <b>{baseCalories} kcal</b>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', color: 'var(--purple-text)' }}>
              <span>Antrenman</span>
              <b>+{burnedCalories} kcal</b>
            </div>
            <div
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                borderTop: '1px solid var(--border)',
                paddingTop: 6,
              }}
            >
              <span style={{ color: 'var(--text-sec)' }}>Toplam Kota</span>
              <b>{totalQuota} kcal</b>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between' }}>
              <span style={{ color: 'var(--text-sec)' }}>Alınan</span>
              <b>{consumedCalories} kcal</b>
            </div>
          </div>
        </div>

        <div className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
          <div className="card-head" style={{ marginBottom: 4 }}>
            <span className="card-label">
              <Flame size={15} /> Antrenman
            </span>
            <span className="pill p-purple">Zorluk 8/10</span>
          </div>
          <div className="tnum">
            <div style={{ fontSize: 28, fontWeight: 800 }}>
              +{burnedCalories} <span style={{ fontSize: 13, color: 'var(--text-muted)' }}>kcal</span>
            </div>
            <div style={{ fontSize: 12.5, color: 'var(--text-sec)', marginTop: 3 }}>Üst Vücut A • 55 dk</div>
          </div>
          <div className="pill p-purple" style={{ borderRadius: 10, padding: '8px 10px' }}>
            Toparlanma için protein hedefin +16 g artırıldı.
          </div>
        </div>

        <div className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
          <div className="card-head" style={{ marginBottom: 4 }}>
            <span className="card-label">
              <Droplets size={15} /> Su Takibi
            </span>
            <span className="pill p-blue">%{waterPct}</span>
          </div>
          <div className="tnum">
            <div style={{ fontSize: 26, fontWeight: 800 }}>
              {(waterMl / 1000).toFixed(2).replace('.', ',')}{' '}
              <span style={{ fontSize: 13, color: 'var(--text-muted)' }}>
                / {(waterTargetMl / 1000).toFixed(2).replace('.', ',')} L
              </span>
            </div>
            <div className="bar-track" style={{ marginTop: 10 }}>
              <div className="bar-fill" style={{ width: `${waterPct}%`, background: 'var(--blue)' }} />
            </div>
          </div>
          <button
            type="button"
            className="pill p-blue"
            style={{ justifyContent: 'space-between', borderRadius: 10, padding: '8px 10px', cursor: 'pointer' }}
            onClick={() => onAddWater(250)}
          >
            <span>{creatineActive ? 'Kreatin (+500 ml) dahil' : 'Standart su hedefi'}</span>
            <b>+250 ml</b>
          </button>
        </div>

        <div className="card" style={{ display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
          <div className="card-head" style={{ marginBottom: 6 }}>
            <span className="card-label">Makro Hedefleri</span>
          </div>
          <div className="tnum" style={{ display: 'flex', flexDirection: 'column', gap: 11 }}>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12.5, marginBottom: 5 }}>
                <span style={{ color: 'var(--text-sec)' }}>Protein</span>
                <b>
                  {proteinConsumed} / {proteinTarget} g
                </b>
              </div>
              <div className="bar-track">
                <div className="bar-fill" style={{ width: `${proteinPct}%`, background: 'var(--purple-bright)' }} />
              </div>
            </div>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12.5, marginBottom: 5 }}>
                <span style={{ color: 'var(--text-sec)' }}>Karbonhidrat</span>
                <b>228 / 345 g</b>
              </div>
              <div className="bar-track">
                <div className="bar-fill" style={{ width: '66%', background: '#eab308' }} />
              </div>
            </div>
            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12.5, marginBottom: 5 }}>
                <span style={{ color: 'var(--text-sec)' }}>Yağ</span>
                <b>58 / 76 g</b>
              </div>
              <div className="bar-track">
                <div className="bar-fill" style={{ width: '76%', background: '#10b981' }} />
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Alt bolum: hizli ogun + aksam tarifi + gunluk */}
      <div className="grid" style={{ gridTemplateColumns: '1.3fr 1fr' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
          <div className="card">
            <div className="card-head">
              <span className="card-title">Hızlı Öğün Ekle</span>
              <span style={{ fontSize: 12, color: 'var(--text-muted)' }}>
                Ne yediğini günlük dilde yaz, makroların işlensin
              </span>
            </div>
            <form className="input-row" onSubmit={handleSubmit}>
              <Mic size={16} color="var(--text-muted)" />
              <input
                value={mealText}
                onChange={(e) => setMealText(e.target.value)}
                placeholder="Örn: 180g ızgara tavuk göğsü ve 1 tabak bulgur pilavı"
              />
              <button type="submit" className="btn-primary" style={{ padding: '7px 14px' }}>
                Kaydet
              </button>
            </form>
            <div className="grid g-3" style={{ marginTop: 12, gap: 10 }}>
              <div className="card-sub">
                <div style={{ fontSize: 12.5, fontWeight: 700 }}>Izgara Tavuk Göğsü</div>
                <div style={{ fontSize: 11.5, color: 'var(--text-muted)', marginTop: 2 }}>180 g • 297 kcal</div>
                <div style={{ fontSize: 11.5, color: 'var(--purple-text)', fontWeight: 700, marginTop: 4 }}>
                  55,8 g protein
                </div>
              </div>
              <div className="card-sub">
                <div style={{ fontSize: 12.5, fontWeight: 700 }}>Bulgur Pilavı</div>
                <div style={{ fontSize: 11.5, color: 'var(--text-muted)', marginTop: 2 }}>1 tabak • 240 kcal</div>
                <div style={{ fontSize: 11.5, color: 'var(--gold)', fontWeight: 600, marginTop: 4 }}>7,2 g protein</div>
              </div>
              <div className="card-sub">
                <div style={{ fontSize: 12.5, fontWeight: 700 }}>Whey İzole</div>
                <div style={{ fontSize: 11.5, color: 'var(--text-muted)', marginTop: 2 }}>1 ölçek • 118 kcal</div>
                <div style={{ fontSize: 11.5, color: 'var(--green)', fontWeight: 700, marginTop: 4 }}>
                  25,0 g protein
                </div>
              </div>
            </div>
          </div>

          <div className="card" style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
            <img
              src="/assets/food_tavuk_sote.png"
              alt="Tavuklu Sebzeli Sote"
              style={{ width: 124, height: 102, borderRadius: 12, objectFit: 'cover', flexShrink: 0 }}
            />
            <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 6 }}>
              <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
                <span className="pill p-green">
                  <ShieldCheck size={13} /> Laktozsuz &amp; Fıstıksız
                </span>
                <span className="pill p-purple">Dolabındakilerle %94 uyumlu</span>
              </div>
              <div style={{ fontSize: 16, fontWeight: 700 }}>Akşam Önerisi: Tavuklu Sebzeli Sote &amp; Pilav</div>
              <div style={{ fontSize: 12, color: 'var(--text-sec)' }}>
                25 dk • 540 kcal • 44 g protein • Kalan makrona tam uyuyor, sadece 1 eksik.
              </div>
            </div>
            <button type="button" className="btn-primary" onClick={() => onNavigate('recipes')}>
              Tarife Git <ArrowRight size={14} />
            </button>
          </div>
        </div>

        <div className="card">
          <div className="card-head">
            <span className="card-title">Bugünün Günlüğü</span>
            <span style={{ fontSize: 12, color: 'var(--purple-text)', fontWeight: 600 }}>{logs.length} kayıt</span>
          </div>
          <div className="tnum" style={{ display: 'flex', flexDirection: 'column' }}>
            {logs.map((log) => (
              <div
                key={log.id}
                style={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  padding: '10px 0',
                  borderBottom: '1px solid var(--border)',
                }}
              >
                <div>
                  <div style={{ fontSize: 13.5, fontWeight: 600, color: log.isWorkout ? 'var(--purple-text)' : 'var(--text)' }}>
                    {log.title}
                  </div>
                  <div style={{ fontSize: 12, color: 'var(--text-muted)' }}>{log.meta}</div>
                </div>
                <div style={{ textAlign: 'right' }}>
                  <div style={{ fontWeight: 700, color: log.isWorkout ? 'var(--purple-bright)' : 'var(--text)' }}>
                    {log.isWorkout ? `+${log.kcal} kcal` : `${log.kcal} kcal`}
                  </div>
                  <div style={{ fontSize: 11.5, color: 'var(--text-sec)' }}>
                    {log.isWorkout ? '14.820 kg hacim' : `${log.proteinG} g protein`}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </>
  )
}
