import { useState } from 'react'
import './App.css'
import { AppLayout } from './components/layout/AppLayout'
import { DictionaryPage } from './pages/DictionaryPage'
import { LandingPage } from './pages/LandingPage'
import { TranslatorPage } from './pages/TranslatorPage'
import type { SupportedLanguageCode } from './types/dictionary'
import type { AppSection } from './types/navigation'

function App() {
  const [activeSection, setActiveSection] = useState<AppSection>('home')
  const [preferredLanguage, setPreferredLanguage] =
    useState<SupportedLanguageCode>('fr')

  const handleNavigate = (
    section: AppSection,
    language?: SupportedLanguageCode,
  ) => {
    if (language) {
      setPreferredLanguage(language)
    }
    setActiveSection(section)
  }

  const renderPage = () => {
    switch (activeSection) {
      case 'home':
        return <LandingPage onNavigate={handleNavigate} />
      case 'dictionary':
        return <DictionaryPage initialLanguage={preferredLanguage} />
      case 'translator':
        return <TranslatorPage initialSourceLanguage={preferredLanguage} />
      default:
        return <LandingPage onNavigate={handleNavigate} />
    }
  }

  return (
    <AppLayout activeSection={activeSection} onSelectSection={setActiveSection}>
      {renderPage()}
    </AppLayout>
  )
}

export default App
