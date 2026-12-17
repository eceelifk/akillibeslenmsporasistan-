import {
  LayoutGrid,
  Dumbbell,
  UtensilsCrossed,
  ShoppingBag,
  Pill,
  User,
  Moon,
  Sun,
} from 'lucide-react'

export type PageKey = 'dashboard' | 'workout' | 'recipes' | 'shopping' | 'supplements' | 'profile'

interface SidebarProps {
  activePage: PageKey
  onNavigate: (page: PageKey) => void
  theme: 'dark' | 'light'
  onThemeChange: (theme: 'dark' | 'light') => void
  weightKg: number
}

// Sol menu: sayfa gecisleri ve varsayilan koyu/acik tema anahtari
export function Sidebar({ activePage, onNavigate, theme, onThemeChange, weightKg }: SidebarProps) {
  const mainItems: { key: PageKey; label: string; icon: React.ReactNode }[] = [
    { key: 'dashboard', label: 'Bugün', icon: <LayoutGrid size={17} /> },
    { key: 'workout', label: 'Antrenman', icon: <Dumbbell size={17} /> },
    { key: 'recipes', label: 'Mutfağım & Tarifler', icon: <UtensilsCrossed size={17} /> },
    { key: 'shopping', label: 'Alışveriş Sepeti', icon: <ShoppingBag size={17} /> },
    { key: 'supplements', label: 'Takviyeler', icon: <Pill size={17} /> },
  ]

  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="logo-mark">M</div>
        <div>
          <div className="brand-txt">Mova</div>
          <div className="brand-sub">Beslenme &amp; Antrenman</div>
        </div>
      </div>

      <div className="nav-sec">Genel Bakış</div>
      {mainItems.map((item) => (
        <button
          key={item.key}
          type="button"
          className={`nav-btn ${activePage === item.key ? 'active' : ''}`}
          onClick={() => onNavigate(item.key)}
        >
          {item.icon}
          <span>{item.label}</span>
        </button>
      ))}

      <div className="nav-sec" style={{ marginTop: 10 }}>
        Hesap
      </div>
      <button
        type="button"
        className={`nav-btn ${activePage === 'profile' ? 'active' : ''}`}
        onClick={() => onNavigate('profile')}
      >
        <User size={17} />
        <span>Profil &amp; Gelişim</span>
      </button>

      {/* Koyu / Acik tema secimi */}
      <div className="theme-toggle" role="group" aria-label="Tema seçimi">
        <button
          type="button"
          className={`theme-opt ${theme === 'dark' ? 'on' : ''}`}
          onClick={() => onThemeChange('dark')}
        >
          <Moon size={13} /> Koyu
        </button>
        <button
          type="button"
          className={`theme-opt ${theme === 'light' ? 'on' : ''}`}
          onClick={() => onThemeChange('light')}
        >
          <Sun size={13} /> Açık
        </button>
      </div>

      <div className="sidebar-footer">
        <img className="avatar-img" src="/assets/avatar_elif.png" alt="Elif Kavak" />
        <div>
          <div style={{ fontSize: 13, fontWeight: 700 }}>Elif Kavak</div>
          <div style={{ fontSize: 11.5, color: 'var(--text-muted)' }}>
            Kas Kazanımı • {weightKg.toFixed(1).replace('.', ',')} kg
          </div>
        </div>
      </div>
    </aside>
  )
}
