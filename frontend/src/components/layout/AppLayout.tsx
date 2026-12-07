import { type ReactNode, useEffect, useState } from 'react'
import { type AppSection } from '../../types/navigation'
import { Sidebar } from './Sidebar'

interface AppLayoutProps {
  activeSection: AppSection
  onSelectSection: (section: AppSection) => void
  children: ReactNode
}

export function AppLayout({
  activeSection,
  onSelectSection,
  children,
}: AppLayoutProps) {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false)

  useEffect(() => {
    if (!isSidebarOpen) {
      return
    }
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        setIsSidebarOpen(false)
      }
    }
    window.addEventListener('keydown', handleKeyDown)
    return () => window.removeEventListener('keydown', handleKeyDown)
  }, [isSidebarOpen])

  return (
    <div className="app-shell">
      <header className="app-header">
        <button
          type="button"
          className="mobile-menu-toggle"
          onClick={() => setIsSidebarOpen((prev) => !prev)}
          aria-expanded={isSidebarOpen}
          aria-controls="app-sidebar"
          aria-label={isSidebarOpen ? 'Fermer le menu' : 'Ouvrir le menu'}
        >
          <svg
            width="22"
            height="22"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.75"
            aria-hidden="true"
          >
            {isSidebarOpen ? (
              <path d="M18 6L6 18M6 6l12 12" />
            ) : (
              <path d="M4 12h16M4 6h16M4 18h16" />
            )}
          </svg>
        </button>
        <span className="app-title-mobile">Dictionnaire &amp; Traducteur</span>
      </header>

      {isSidebarOpen ? (
        <div
          className="sidebar-backdrop"
          aria-hidden="true"
          onClick={() => setIsSidebarOpen(false)}
        />
      ) : null}

      <Sidebar
        activeSection={activeSection}
        onSelectSection={onSelectSection}
        isOpen={isSidebarOpen}
        onClose={() => setIsSidebarOpen(false)}
      />

      <main className="app-main" id="main-content">
        <div className="app-container">{children}</div>
      </main>

      <footer className="app-footer">
        <div className="app-footer__inner">
          <span>Dictionnaire &amp; Traducteur — Projet universitaire</span>
          <span className="app-footer__sep" aria-hidden="true">
            •
          </span>
          <span>Données lexicographiques issues de Wiktionary (CC BY-SA 4.0)</span>
        </div>
      </footer>
    </div>
  )
}
