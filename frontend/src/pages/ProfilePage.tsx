import { ShieldCheck, Lock, Camera, X } from 'lucide-react'

interface ProfileProps {
  heightCm: number
  weightKg: number
  age: number
  goal: 'bulk' | 'cut' | 'maintain'
  allergens: string[]
  bmr: number
  tdee: number
  dailyCalories: number
  onUpdateBiometrics: (patch: { heightCm?: number; weightKg?: number; age?: number; goal?: 'bulk' | 'cut' | 'maintain' }) => void
  onToggleAllergen: (code: string) => void
}

const ALL_ALLERGENS = [
  { code: 'sut_laktoz', label: 'Laktoz / Süt Ürünleri' },
  { code: 'kuruyemis', label: 'Yer Fıstığı & Kuruyemiş' },
  { code: 'gluten', label: 'Gluten' },
  { code: 'yumurta', label: 'Yumurta' },
  { code: 'susam', label: 'Susam' },
  { code: 'balik', label: 'Deniz Ürünleri' },
  { code: 'soya', label: 'Soya' },
]

// Biyometrik profil, alerjen kisitlari ve Before/After gelisim galerisi
export function ProfilePage({
  heightCm,
  weightKg,
  age,
  goal,
  allergens,
  bmr,
  tdee,
  dailyCalories,
  onUpdateBiometrics,
  onToggleAllergen,
}: ProfileProps) {
  return (
    <>
      <div className="topbar">
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <img
            src="/assets/avatar_elif.png"
            alt="Elif Kavak"
            style={{ width: 58, height: 58, borderRadius: '50%', objectFit: 'cover', border: '2.5px solid var(--purple)' }}
          />
          <div>
            <h1 className="title">Elif Kavak — Profil &amp; Fiziksel Gelişim</h1>
            <p className="subtitle">
              Ölçülerin, beslenme kısıtların ve yalnızca cihazında saklanan özel gelişim fotoğrafların.
            </p>
          </div>
        </div>
        <span className="pill p-green">
          <ShieldCheck size={14} /> Alerjen Koruması Açık
        </span>
      </div>

      <div className="grid" style={{ gridTemplateColumns: '1.22fr 1fr' }}>
        <div className="card" style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          <div className="card-title">Biyometrik Ölçüler ve Günlük Hedefler</div>

          <div className="grid g-4 tnum" style={{ gap: 10 }}>
            <label className="card-sub">
              <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>Boy (cm)</div>
              <input
                type="number"
                value={heightCm}
                onChange={(e) => onUpdateBiometrics({ heightCm: Number(e.target.value) })}
                style={{ width: '100%', background: 'transparent', border: 'none', fontSize: 19, fontWeight: 700, marginTop: 4 }}
              />
            </label>
            <label className="card-sub">
              <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>Kilo (kg)</div>
              <input
                type="number"
                step="0.5"
                value={weightKg}
                onChange={(e) => onUpdateBiometrics({ weightKg: Number(e.target.value) })}
                style={{ width: '100%', background: 'transparent', border: 'none', fontSize: 19, fontWeight: 700, marginTop: 4 }}
              />
            </label>
            <label className="card-sub">
              <div style={{ fontSize: 11, color: 'var(--text-muted)' }}>Yaş</div>
              <input
                type="number"
                value={age}
                onChange={(e) => onUpdateBiometrics({ age: Number(e.target.value) })}
                style={{ width: '100%', background: 'transparent', border: 'none', fontSize: 19, fontWeight: 700, marginTop: 4 }}
              />
            </label>
            <div className="card-sub" style={{ borderColor: 'var(--border-accent)', background: 'var(--purple-soft)' }}>
              <div style={{ fontSize: 11, color: 'var(--purple-text)' }}>Günlük Kota</div>
              <div style={{ fontSize: 19, fontWeight: 800, marginTop: 4 }}>{dailyCalories} kcal</div>
            </div>
          </div>

          <div className="tnum" style={{ fontSize: 12.5, color: 'var(--text-sec)' }}>
            Mifflin-St Jeor Hesabı: <b>BMR {bmr} kcal</b> • <b>TDEE {tdee} kcal</b>
          </div>

          <div>
            <div style={{ fontSize: 12.5, fontWeight: 600, color: 'var(--text-sec)', marginBottom: 9 }}>
              Fizyolojik Hedef
            </div>
            <div className="grid g-3" style={{ gap: 10 }}>
              {[
                { key: 'bulk' as const, title: 'Kas Kazanımı', desc: '+250 kcal • Yüksek protein' },
                { key: 'cut' as const, title: 'Yağ Yakımı', desc: '-400 kcal • Definasyon' },
                { key: 'maintain' as const, title: 'Form Koruma', desc: 'TDEE dengesi • Kondisyon' },
              ].map((g) => (
                <button
                  key={g.key}
                  type="button"
                  onClick={() => onUpdateBiometrics({ goal: g.key })}
                  className="card-sub"
                  style={{
                    textAlign: 'left',
                    cursor: 'pointer',
                    borderColor: goal === g.key ? 'var(--purple-bright)' : 'var(--border)',
                    background: goal === g.key ? 'var(--purple-soft)' : 'var(--card-sub)',
                  }}
                >
                  <div style={{ fontSize: 13.5, fontWeight: 700 }}>{g.title}</div>
                  <div style={{ fontSize: 11.5, color: 'var(--text-sec)', marginTop: 4 }}>{g.desc}</div>
                </button>
              ))}
            </div>
          </div>

          <div>
            <div style={{ fontSize: 12.5, fontWeight: 600, color: 'var(--text-sec)', marginBottom: 9 }}>
              Gıda Alerjileri ve Hassasiyetler
            </div>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
              {ALL_ALLERGENS.map((al) => {
                const active = allergens.includes(al.code)
                return (
                  <button
                    key={al.code}
                    type="button"
                    onClick={() => onToggleAllergen(al.code)}
                    className={`pill ${active ? 'p-purple' : 'p-muted'}`}
                    style={{ padding: '7px 12px', cursor: 'pointer' }}
                  >
                    {active ? <X size={12} /> : '+'} {al.label}
                  </button>
                )
              })}
            </div>
          </div>
        </div>

        {/* Before / After fiziksel gelisim galerisi */}
        <div className="card-accent" style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
          <div className="card-head" style={{ marginBottom: 0 }}>
            <div>
              <div className="card-title">Fiziksel Gelişim (Önce / Sonra)</div>
              <div style={{ fontSize: 12, color: 'var(--text-sec)' }}>10 haftalık kas kazanımı dönüşüm takibi</div>
            </div>
            <button type="button" className="btn-primary" style={{ padding: '7px 12px', fontSize: 12 }}>
              <Camera size={14} /> Fotoğraf Ekle
            </button>
          </div>

          <div className="grid g-2" style={{ gap: 12 }}>
            <div style={{ position: 'relative', borderRadius: 14, overflow: 'hidden', border: '1px solid var(--border)' }}>
              <img
                src="/assets/progress_before.png"
                alt="Önce"
                style={{ width: '100%', height: 320, objectFit: 'cover', objectPosition: 'top center', display: 'block' }}
              />
              <span
                style={{
                  position: 'absolute',
                  top: 10,
                  left: 10,
                  background: 'rgba(11,10,15,0.82)',
                  color: '#fff',
                  padding: '4px 10px',
                  borderRadius: 999,
                  fontSize: 11,
                  fontWeight: 700,
                }}
              >
                ÖNCE • Başlangıç
              </span>
              <div
                style={{
                  position: 'absolute',
                  inset: 'auto 0 0 0',
                  background: 'linear-gradient(0deg, rgba(11,10,15,0.92), transparent)',
                  padding: '26px 12px 10px',
                  color: '#fff',
                }}
              >
                <div className="tnum" style={{ fontWeight: 800 }}>56,8 kg</div>
                <div style={{ fontSize: 11, opacity: 0.85 }}>12 Ekim 2026 • 1. Hafta</div>
              </div>
            </div>

            <div
              style={{
                position: 'relative',
                borderRadius: 14,
                overflow: 'hidden',
                border: '1.5px solid var(--purple-bright)',
              }}
            >
              <img
                src="/assets/progress_after.png"
                alt="Sonra"
                style={{ width: '100%', height: 320, objectFit: 'cover', objectPosition: 'top center', display: 'block' }}
              />
              <span
                style={{
                  position: 'absolute',
                  top: 10,
                  left: 10,
                  background: 'var(--purple)',
                  color: '#fff',
                  padding: '4px 10px',
                  borderRadius: 999,
                  fontSize: 11,
                  fontWeight: 700,
                }}
              >
                SONRA • Güncel
              </span>
              <div
                style={{
                  position: 'absolute',
                  inset: 'auto 0 0 0',
                  background: 'linear-gradient(0deg, rgba(11,10,15,0.94), transparent)',
                  padding: '26px 12px 10px',
                  color: '#fff',
                }}
              >
                <div className="tnum" style={{ fontWeight: 800 }}>
                  {weightKg.toFixed(1).replace('.', ',')} kg <span style={{ color: '#34d399', fontSize: 12 }}>(+2,7 kg)</span>
                </div>
                <div style={{ fontSize: 11, opacity: 0.9 }}>17 Aralık 2026 • 10. Hafta</div>
              </div>
            </div>
          </div>

          <div
            className="card-sub"
            style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontSize: 11.5 }}
          >
            <span style={{ display: 'inline-flex', alignItems: 'center', gap: 6, color: 'var(--text-sec)' }}>
              <Lock size={13} /> Gelişim fotoğrafların yalnızca kendi cihazında saklanır.
            </span>
          </div>
        </div>
      </div>
    </>
  )
}
