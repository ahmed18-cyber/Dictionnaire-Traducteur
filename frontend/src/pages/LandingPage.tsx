import { useState } from 'react'
import { CanvasContainer } from '../components/3d/CanvasContainer'
import type { SupportedLanguageCode } from '../types/dictionary'
import type { AppSection } from '../types/navigation'
import { getLanguageDisplayLabel, isRtlLanguage } from '../utils/language'

interface ShowcaseLanguage {
  code: SupportedLanguageCode
  nativeLabel: string
  note: string
}

const SHOWCASE_LANGUAGES: readonly ShowcaseLanguage[] = [
  { code: 'fr', nativeLabel: 'Français', note: 'Dictionnaire & traduction' },
  { code: 'en', nativeLabel: 'English', note: 'Définitions & citations' },
  { code: 'ar', nativeLabel: 'العربية', note: 'Support complet droite-à-gauche' },
  { code: 'es', nativeLabel: 'Español', note: 'Paires vérifiées bidirectionnelles' },
]

interface LandingPageProps {
  onNavigate: (section: AppSection, preferredLanguage?: SupportedLanguageCode) => void
}

export function LandingPage({ onNavigate }: LandingPageProps) {
  const [activeLanguage, setActiveLanguage] = useState<SupportedLanguageCode>('fr')

  return (
    <section className="page-section" aria-labelledby="landing-heading">
      <div className="landing-hero">
        <div className="landing-hero__copy">
          <p className="landing-eyebrow">ÉDITION ACADÉMIQUE • QUATRE LANGUES</p>
          <h2 id="landing-heading" className="landing-title serif-heading">
            La langue, sculptée avec précision.
          </h2>
          <p className="landing-subtitle">
            Explorez les définitions, la phonétique et les nuances lexicales grâce au
            dictionnaire multilingue, ou traduisez vos textes instantanément entre le
            français, l’anglais, l’arabe et l’espagnol.
          </p>

          <div className="landing-actions">
            <button
              type="button"
              className="btn btn--primary"
              onClick={() => onNavigate('dictionary', activeLanguage)}
            >
              Ouvrir le dictionnaire
            </button>
            <button
              type="button"
              className="btn btn--secondary"
              onClick={() => onNavigate('translator', activeLanguage)}
            >
              Ouvrir le traducteur
            </button>
          </div>
        </div>

        <div className="landing-stage">
          <CanvasContainer activeLanguage={activeLanguage} />
          <div className="landing-stage__caption">
            <span>Orbite active</span>
            <span
              className="landing-stage__lang"
              lang={activeLanguage}
              dir={isRtlLanguage(activeLanguage) ? 'rtl' : 'ltr'}
            >
              {getLanguageDisplayLabel(activeLanguage)}
            </span>
          </div>
        </div>
      </div>

      <div className="landing-languages" role="group" aria-label="Langues prises en charge">
        {SHOWCASE_LANGUAGES.map((lang) => {
          const isActive = activeLanguage === lang.code
          const rtl = isRtlLanguage(lang.code)
          return (
            <button
              key={lang.code}
              type="button"
              className={`lang-showcase-card ${isActive ? 'is-active' : ''}`}
              aria-pressed={isActive}
              onMouseEnter={() => setActiveLanguage(lang.code)}
              onFocus={() => setActiveLanguage(lang.code)}
              onClick={() => setActiveLanguage(lang.code)}
            >
              <span className="lang-showcase-card__code">{lang.code.toUpperCase()}</span>
              <span
                className={`lang-showcase-card__native ${rtl ? 'is-rtl' : ''}`}
                lang={lang.code}
                dir={rtl ? 'rtl' : 'ltr'}
              >
                {lang.nativeLabel}
              </span>
              <span className="lang-showcase-card__note">{lang.note}</span>
            </button>
          )
        })}
      </div>

      <div className="landing-pillars">
        <article className="pillar-card">
          <h3 className="pillar-card__title">Dictionnaire structuré</h3>
          <p className="pillar-card__text">
            Définitions classées par catégorie grammaticale, prononciation API, formes
            fléchies, exemples et traductions filtrées sur les 4 langues cibles.
          </p>
        </article>
        <article className="pillar-card">
          <h3 className="pillar-card__title">Traduction vérifiée</h3>
          <p className="pillar-card__text">
            Traduction propulsée par LibreTranslate avec détection automatique de la
            langue, inversion rapide et vérification dynamique des paires actives.
          </p>
        </article>
        <article className="pillar-card">
          <h3 className="pillar-card__title">Historique &amp; favoris</h3>
          <p className="pillar-card__text">
            Retrouvez vos recherches récentes et épinglez vos mots ou traductions utiles
            localement dans votre navigateur.
          </p>
        </article>
      </div>
    </section>
  )
}
