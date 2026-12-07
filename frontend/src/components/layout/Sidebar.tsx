import type { ReactNode } from 'react'
import { type AppSection } from '../../types/navigation'

interface SidebarProps {
  activeSection: AppSection
  onSelectSection: (section: AppSection) => void
  isOpen: boolean
  onClose: () => void
}

interface SidebarNavItem {
  id: AppSection
  label: string
  subtitle: string
  icon: ReactNode
}

const NAV_ITEMS: readonly SidebarNavItem[] = [
  {
    id: 'home',
    label: 'Accueil',
    subtitle: 'Vue d’ensemble',
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.75" aria-hidden="true">
        <path d="M3 10.5L12 3l9 7.5" />
        <path d="M5 9.5V20a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9.5" />
      </svg>
    ),
  },
  {
    id: 'dictionary',
    label: 'Dictionnaire',
    subtitle: 'Définitions & phonétique',
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.75" aria-hidden="true">
        <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20" />
        <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z" />
      </svg>
    ),
  },
  {
    id: 'translator',
    label: 'Traducteur',
    subtitle: '4 langues & détection',
    icon: (
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.75" aria-hidden="true">
        <path d="M5 8l6 6" />
        <path d="M4 14l6-6 2-3" />
        <path d="M2 5h12" />
        <path d="M7 2h1" />
        <path d="M22 22l-5-10-5 10" />
        <path d="M14 18h6" />
      </svg>
    ),
  },
]

export function Sidebar({
  activeSection,
  onSelectSection,
  isOpen,
  onClose,
}: SidebarProps) {
  return (
    <aside
      id="app-sidebar"
      className={`app-sidebar ${isOpen ? 'is-open' : ''}`}
      aria-label="Barre latérale"
    >
      <div className="app-sidebar__brand">
        <p className="app-sidebar__eyebrow">ESPACE LINGUISTIQUE</p>
        <h1 className="app-sidebar__title">Dictionnaire &amp; Traducteur</h1>
      </div>

      <nav className="app-sidebar__nav" aria-label="Navigation principale">
        {NAV_ITEMS.map((item) => {
          const isActive = activeSection === item.id
          return (
            <button
              key={item.id}
              type="button"
              className={`app-sidebar__btn ${isActive ? 'is-active' : ''}`}
              aria-current={isActive ? 'page' : undefined}
              onClick={() => {
                onSelectSection(item.id)
                onClose()
              }}
            >
              <span className="app-sidebar__icon">{item.icon}</span>
              <span className="app-sidebar__text">
                <span className="app-sidebar__label">{item.label}</span>
                <span className="app-sidebar__sub">{item.subtitle}</span>
              </span>
            </button>
          )
        })}
      </nav>

      <div className="app-sidebar__footer">
        <p className="app-sidebar__langs">FR • EN • AR • ES</p>
        <p className="app-sidebar__meta">Édition académique</p>
      </div>
    </aside>
  )
}
