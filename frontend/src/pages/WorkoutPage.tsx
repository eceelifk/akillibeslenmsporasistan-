import { useState } from 'react'
import { Check, ArrowLeftRight, TrendingUp, Calendar } from 'lucide-react'
import { ExerciseItem, calcBrzycki1RM } from '../data/initialData'

interface WorkoutProps {
  exercises: ExerciseItem[]
  onToggleComplete: (id: string) => void
  onSubstitute: (exerciseId: string, newName: string, newEquipment: string) => void
  onFinishWorkout: () => void
}

// Antrenman ekrani: fotografli form rehberi, 1RM egrisi, alet dolu ikamesi ve program ilerleme cubugu
export function WorkoutPage({ exercises, onToggleComplete, onSubstitute, onFinishWorkout }: WorkoutProps) {
  const [selectedId, setSelectedId] = useState(exercises[0]?.id ?? '')
  const activeEx = exercises.find((e) => e.id === selectedId) ?? exercises[0]
  const totalVolume = exercises.reduce((acc, ex) => acc + ex.sets * ex.reps * ex.weightKg, 0)

  return (
    <>
      <div className="topbar">
        <div>
          <h1 className="title">Üst Vücut A — Kuvvet &amp; Hipertrofi</h1>
          <p className="subtitle">
            Fotoğraflı form rehberi, 1RM kuvvet analitiği ve ekipman doluysa tek tıkla hareket değişimi.
          </p>
        </div>
        <div className="top-actions">
          <button type="button" className="btn-primary" onClick={onFinishWorkout}>
            <Check size={15} /> Antrenmanı Bitir (+465 kcal)
          </button>
        </div>
      </div>

      <div className="grid" style={{ gridTemplateColumns: '1.38fr 1fr' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
          {/* Hareket tablosu */}
          <div className="card">
            <div className="card-head">
              <span className="card-title">Bugünkü Hareketler</span>
              <span className="pill p-green">
                <TrendingUp size={13} /> Toplam Hacim: {totalVolume.toLocaleString('tr-TR')} kg
              </span>
            </div>
            <table className="tnum">
              <thead>
                <tr>
                  <th>Hareket</th>
                  <th>Set × Tekrar</th>
                  <th>Ağırlık</th>
                  <th>1RM</th>
                  <th>Durum</th>
                </tr>
              </thead>
              <tbody>
                {exercises.map((ex) => {
                  const isSel = ex.id === activeEx.id
                  const oneRm = calcBrzycki1RM(ex.weightKg, ex.reps)
                  return (
                    <tr
                      key={ex.id}
                      onClick={() => setSelectedId(ex.id)}
                      style={{
                        cursor: 'pointer',
                        background: isSel ? 'var(--purple-soft)' : 'transparent',
                      }}
                    >
                      <td>
                        <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                          <img
                            src={ex.imgStart}
                            alt={ex.name}
                            style={{ width: 48, height: 36, borderRadius: 7, objectFit: 'cover' }}
                          />
                          <div>
                            <b>{ex.name}</b>
                            <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>{ex.equipment}</div>
                          </div>
                        </div>
                      </td>
                      <td>
                        {ex.sets} × {ex.reps}
                      </td>
                      <td>
                        <b>{ex.weightKg} kg</b>
                      </td>
                      <td>
                        <span className="pill p-gold">{oneRm} kg</span>
                      </td>
                      <td>
                        <button
                          type="button"
                          className={`pill ${ex.completed ? 'p-green' : 'p-purple'}`}
                          style={{ cursor: 'pointer' }}
                          onClick={(e) => {
                            e.stopPropagation()
                            onToggleComplete(ex.id)
                          }}
                        >
                          {ex.completed ? (
                            <>
                              <Check size={12} /> Tamam
                            </>
                          ) : (
                            'Tamamla'
                          )}
                        </button>
                      </td>
                    </tr>
                  )
                })}
              </tbody>
            </table>
          </div>

          {/* 1RM kuvvet gelisimi grafigi */}
          <div className="card">
            <div className="card-head">
              <span className="card-title">{activeEx.name} — 1RM Kuvvet Gelişimi (Son 6 Hafta)</span>
              <span className="pill p-gold">Gelecek hafta +2,5 kg önerisi</span>
            </div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
              <svg width="100%" height="135" viewBox="0 0 460 135" style={{ flex: 1 }}>
                <defs>
                  <linearGradient id="rmFade" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor="#8b5cf6" stopOpacity="0.32" />
                    <stop offset="100%" stopColor="#8b5cf6" stopOpacity="0" />
                  </linearGradient>
                </defs>
                <g stroke="var(--border)" strokeWidth="1">
                  <line x1="36" y1="18" x2="442" y2="18" />
                  <line x1="36" y1="50" x2="442" y2="50" />
                  <line x1="36" y1="82" x2="442" y2="82" />
                  <line x1="36" y1="112" x2="442" y2="112" />
                </g>
                <g fill="var(--text-muted)" fontSize="10">
                  <text x="2" y="22">70kg</text>
                  <text x="2" y="54">65kg</text>
                  <text x="2" y="86">60kg</text>
                  <text x="2" y="115">55kg</text>
                  <text x="52" y="130">Hft 1</text>
                  <text x="128" y="130">Hft 2</text>
                  <text x="204" y="130">Hft 3</text>
                  <text x="280" y="130">Hft 4</text>
                  <text x="356" y="130">Hft 5</text>
                  <text x="418" y="130" fill="var(--text)" fontWeight="700">Bugün</text>
                </g>
                <path
                  d="M 60,104 L 136,92 L 212,80 L 288,62 L 364,48 L 430,26 L 430,112 L 60,112 Z"
                  fill="url(#rmFade)"
                />
                <polyline
                  fill="none"
                  stroke="#a78bfa"
                  strokeWidth="3"
                  strokeLinecap="round"
                  points="60,104 136,92 212,80 288,62 364,48 430,26"
                />
                {[
                  [60, 104],
                  [136, 92],
                  [212, 80],
                  [288, 62],
                  [364, 48],
                  [430, 26],
                ].map(([cx, cy], idx) => (
                  <circle
                    key={idx}
                    cx={cx}
                    cy={cy}
                    r={idx === 5 ? 5 : 4}
                    fill={idx === 5 ? '#fde047' : 'var(--bg)'}
                    stroke="#a78bfa"
                    strokeWidth="2.4"
                  />
                ))}
              </svg>
              <div className="card-sub" style={{ width: 165 }}>
                <div style={{ fontSize: 10.5, color: 'var(--text-muted)', fontWeight: 600 }}>6 HAFTALIK ARTIŞ</div>
                <div className="tnum" style={{ fontSize: 21, fontWeight: 800, color: 'var(--gold)', margin: '4px 0' }}>
                  +9,8 kg
                </div>
                <div style={{ fontSize: 11.5, color: 'var(--text-sec)', lineHeight: 1.45 }}>
                  Son 2 haftada hedef tekrarları zorlanmadan tamamladın.
                </div>
              </div>
            </div>
          </div>

          {/* 12 haftalik program suresi ve ilerleme cubugu */}
          <div className="card-accent">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 9 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                <Calendar size={15} color="var(--purple-text)" />
                <b style={{ fontSize: 13.5 }}>Program Süreci: 4 Günlük Üst/Alt Hipertrofi</b>
                <span className="pill p-purple">6. Hafta / 12 Hafta</span>
              </div>
              <span className="tnum" style={{ fontSize: 12.5, fontWeight: 700, color: 'var(--gold)' }}>
                %50 Tamamlandı • Bitişe 38 Gün
              </span>
            </div>
            <div className="bar-track" style={{ height: 9 }}>
              <div
                className="bar-fill"
                style={{ width: '50%', background: 'linear-gradient(90deg, #6d28d9 0%, #8b5cf6 75%, #fde047 100%)' }}
              />
            </div>
            <div
              className="tnum"
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                fontSize: 11.5,
                color: 'var(--text-sec)',
                marginTop: 8,
              }}
            >
              <span>Başlangıç: 02 Kas 2026 (45 gündür devam ediyor)</span>
              <span style={{ color: 'var(--green)', fontWeight: 600 }}>24 / 48 Antrenman</span>
              <span>Hedef Bitiş: 24 Oca 2027</span>
            </div>
          </div>
        </div>

        {/* Sag sutun: cift kareli fotografli form rehberi + alet dolu ikame */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
          <div className="card">
            <div className="card-head">
              <div>
                <div className="card-title">{activeEx.name} — Form Rehberi</div>
                <div style={{ fontSize: 11.5, color: 'var(--text-sec)' }}>{activeEx.muscle}</div>
              </div>
              <span className="pill p-muted">{activeEx.equipment}</span>
            </div>
            <div className="grid g-2" style={{ gap: 10, marginBottom: 12 }}>
              <div style={{ position: 'relative', borderRadius: 10, overflow: 'hidden', border: '1px solid var(--border)' }}>
                <img src={activeEx.imgStart} alt="Başlangıç" style={{ width: '100%', height: 132, objectFit: 'cover' }} />
                <span
                  style={{
                    position: 'absolute',
                    bottom: 6,
                    left: 6,
                    background: 'rgba(11,10,15,0.85)',
                    color: '#fff',
                    fontSize: 10.5,
                    fontWeight: 700,
                    padding: '3px 8px',
                    borderRadius: 6,
                  }}
                >
                  1. Başlangıç Formu
                </span>
              </div>
              <div
                style={{
                  position: 'relative',
                  borderRadius: 10,
                  overflow: 'hidden',
                  border: '1.5px solid var(--purple)',
                }}
              >
                <img src={activeEx.imgPeak} alt="Tepe Kasılma" style={{ width: '100%', height: 132, objectFit: 'cover' }} />
                <span
                  style={{
                    position: 'absolute',
                    bottom: 6,
                    left: 6,
                    background: 'var(--purple-deep)',
                    color: '#fff',
                    fontSize: 10.5,
                    fontWeight: 700,
                    padding: '3px 8px',
                    borderRadius: 6,
                  }}
                >
                  2. İniş / Kasılma
                </span>
              </div>
            </div>
            <div style={{ fontSize: 12.5, color: 'var(--text-sec)', lineHeight: 1.55, display: 'flex', flexDirection: 'column', gap: 6 }}>
              {activeEx.steps.map((step, i) => (
                <div key={i}>
                  <b style={{ color: 'var(--purple-text)' }}>{i + 1}.</b> {step}
                </div>
              ))}
            </div>
          </div>

          <div className="card" style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            <div className="card-head" style={{ marginBottom: 2 }}>
              <span className="card-title">Alet Dolu mu? Hemen Değiştir</span>
              <span className="pill p-purple">Aynı Kas Grubu</span>
            </div>
            {activeEx.substitutes.map((sub) => (
              <div
                key={sub.name}
                className="card-sub"
                style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 10 }}
              >
                <div>
                  <b style={{ fontSize: 13 }}>{sub.name}</b>
                  <div style={{ fontSize: 11.5, color: 'var(--text-sec)', marginTop: 2 }}>
                    {sub.equipment} • {sub.note} • <b>%{sub.matchPct} Uyum</b>
                  </div>
                </div>
                <button
                  type="button"
                  className="btn-secondary"
                  style={{ padding: '6px 11px', fontSize: 11.5 }}
                  onClick={() => onSubstitute(activeEx.id, sub.name, sub.equipment)}
                >
                  <ArrowLeftRight size={12} /> Değiştir
                </button>
              </div>
            ))}
          </div>
        </div>
      </div>
    </>
  )
}
