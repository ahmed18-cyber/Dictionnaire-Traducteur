import { useEffect, useMemo, useRef, useState } from 'react'
import { EmptyState } from '../components/common/EmptyState'
import { ErrorBanner } from '../components/common/ErrorBanner'
import type { SelectOption } from '../components/common/LanguageSelect'
import { LoadingState } from '../components/common/LoadingState'
import { DictionaryResults } from '../components/dictionary/DictionaryResults'
import { DictionarySavedPanel } from '../components/dictionary/DictionarySavedPanel'
import { DictionarySearchForm } from '../components/dictionary/DictionarySearchForm'
import { dictionaryApi } from '../services/dictionaryApi'
import { ApiRequestError } from '../types/api'
import type {
  DictionaryLanguageInfo,
  DictionaryLookupResponse,
  SupportedLanguageCode,
} from '../types/dictionary'
import type {
  DictionaryFavoriteItem,
  DictionaryHistoryItem,
} from '../types/user'
import { DEFAULT_DICTIONARY_LANGUAGES } from '../utils/language'
import { readStorageList, STORAGE_KEYS, writeStorageList } from '../utils/storage'

const MAX_HISTORY_ITEMS = 20

function buildEntryId(language: SupportedLanguageCode, word: string): string {
  return `${language}:${word.trim().toLowerCase()}`
}

function validateWordInput(value: string): string | null {
  const trimmed = value.trim()
  if (!trimmed) {
    return 'Veuillez saisir un mot à rechercher.'
  }
  if (trimmed.length > 100) {
    return 'Le mot ne doit pas dépasser 100 caractères.'
  }
  if (/[/\\?#]/.test(trimmed)) {
    return 'Le mot contient des caractères non autorisés.'
  }
  if (!/\p{L}/u.test(trimmed)) {
    return 'Le mot doit contenir au moins une lettre.'
  }
  return null
}

interface DictionaryPageProps {
  initialLanguage?: SupportedLanguageCode
}

export function DictionaryPage({ initialLanguage = 'fr' }: DictionaryPageProps) {
  const [word, setWord] = useState('')
  const [language, setLanguage] = useState<SupportedLanguageCode>(initialLanguage)
  const [verifiedLanguages, setVerifiedLanguages] = useState<DictionaryLanguageInfo[] | null>(
    null,
  )
  const [validationError, setValidationError] = useState<string | null>(null)
  const [isLoading, setIsLoading] = useState(false)
  const [errorMessage, setErrorMessage] = useState<string | null>(null)
  const [results, setResults] = useState<DictionaryLookupResponse | null>(null)

  const [history, setHistory] = useState<DictionaryHistoryItem[]>(() =>
    readStorageList<DictionaryHistoryItem>(STORAGE_KEYS.dictionaryHistory),
  )
  const [favorites, setFavorites] = useState<DictionaryFavoriteItem[]>(() =>
    readStorageList<DictionaryFavoriteItem>(STORAGE_KEYS.dictionaryFavorites),
  )

  const abortRef = useRef<AbortController | null>(null)

  useEffect(() => {
    const controller = new AbortController()
    dictionaryApi
      .getLanguages(controller.signal)
      .then((response) => {
        if (response.languages.length > 0) {
          setVerifiedLanguages(response.languages)
          setLanguage((current) =>
            response.languages.some((item) => item.code === current)
              ? current
              : response.languages[0].code,
          )
        }
      })
      .catch(() => {
        // Keep default target language labels if backend is not running yet.
      })

    return () => {
      controller.abort()
    }
  }, [])

  useEffect(() => {
    return () => {
      abortRef.current?.abort()
    }
  }, [])

  const languageOptions: readonly SelectOption[] = useMemo(() => {
    if (verifiedLanguages && verifiedLanguages.length > 0) {
      return verifiedLanguages.map((item) => ({
        value: item.code,
        label: item.native_name,
      }))
    }
    return DEFAULT_DICTIONARY_LANGUAGES.map((item) => ({
      value: item.code,
      label: item.label,
    }))
  }, [verifiedLanguages])

  const recordHistory = (response: DictionaryLookupResponse) => {
    const id = buildEntryId(response.language.code, response.word)
    const entry: DictionaryHistoryItem = {
      id,
      word: response.word,
      language: response.language.code,
      languageLabel: response.language.native_name,
      partOfSpeech: response.entries[0]?.part_of_speech ?? null,
      timestamp: Date.now(),
    }
    setHistory((prev) => {
      const next = [entry, ...prev.filter((item) => item.id !== id)].slice(
        0,
        MAX_HISTORY_ITEMS,
      )
      writeStorageList(STORAGE_KEYS.dictionaryHistory, next)
      return next
    })
  }

  const performLookup = async (targetLanguage: SupportedLanguageCode, query: string) => {
    abortRef.current?.abort()
    const controller = new AbortController()
    abortRef.current = controller

    setIsLoading(true)
    setErrorMessage(null)

    try {
      const response = await dictionaryApi.lookupWord(
        targetLanguage,
        query,
        controller.signal,
      )
      setResults(response)
      recordHistory(response)
    } catch (error) {
      if (error instanceof DOMException && error.name === 'AbortError') {
        return
      }
      setResults(null)
      if (error instanceof ApiRequestError) {
        setErrorMessage(error.message)
      } else {
        setErrorMessage('Une erreur inattendue est survenue lors de la recherche.')
      }
    } finally {
      if (abortRef.current === controller) {
        setIsLoading(false)
      }
    }
  }

  const handleSubmit = () => {
    const validation = validateWordInput(word)
    if (validation) {
      setValidationError(validation)
      return
    }
    setValidationError(null)
    void performLookup(language, word.trim())
  }

  const handleClear = () => {
    abortRef.current?.abort()
    setWord('')
    setValidationError(null)
    setErrorMessage(null)
    setResults(null)
    setIsLoading(false)
  }

  const currentResultId = results
    ? buildEntryId(results.language.code, results.word)
    : null
  const isCurrentFavorite = currentResultId
    ? favorites.some((item) => item.id === currentResultId)
    : false

  const handleToggleFavorite = () => {
    if (!results) {
      return
    }
    const id = buildEntryId(results.language.code, results.word)
    setFavorites((prev) => {
      const exists = prev.some((item) => item.id === id)
      const next = exists
        ? prev.filter((item) => item.id !== id)
        : [
            {
              id,
              word: results.word,
              language: results.language.code,
              languageLabel: results.language.native_name,
              partOfSpeech: results.entries[0]?.part_of_speech ?? null,
              savedAt: Date.now(),
            },
            ...prev,
          ]
      writeStorageList(STORAGE_KEYS.dictionaryFavorites, next)
      return next
    })
  }

  const handleSelectSavedWord = (
    savedLanguage: SupportedLanguageCode,
    savedWord: string,
  ) => {
    setLanguage(savedLanguage)
    setWord(savedWord)
    setValidationError(null)
    void performLookup(savedLanguage, savedWord)
  }

  return (
    <section className="page-section" aria-labelledby="dictionary-heading">
      <div className="page-intro">
        <h2 id="dictionary-heading" className="page-title">
          Dictionnaire multilingue
        </h2>
        <p className="page-description">
          Recherchez un mot en français, anglais, arabe ou espagnol pour consulter
          ses définitions, sa phonétique, ses exemples et ses relations lexicales.
        </p>
      </div>

      <DictionarySearchForm
        word={word}
        language={language}
        languageOptions={languageOptions}
        isLoading={isLoading}
        validationError={validationError}
        onWordChange={(value) => {
          setWord(value)
          if (validationError) {
            setValidationError(null)
          }
        }}
        onLanguageChange={setLanguage}
        onClear={handleClear}
        onSubmit={handleSubmit}
      />

      {isLoading ? (
        <LoadingState message="Recherche de la définition en cours…" />
      ) : null}

      {!isLoading && errorMessage ? (
        <ErrorBanner
          title="Recherche impossible"
          message={errorMessage}
          onRetry={word.trim() ? handleSubmit : undefined}
        />
      ) : null}

      {!isLoading && !errorMessage && results ? (
        <DictionaryResults
          results={results}
          isFavorite={isCurrentFavorite}
          onToggleFavorite={handleToggleFavorite}
        />
      ) : null}

      {!isLoading && !errorMessage && !results ? (
        <EmptyState
          title="Aucune recherche effectuée"
          description="Saisissez un mot ci-dessus et choisissez sa langue pour afficher sa fiche lexicale complète."
        />
      ) : null}

      <DictionarySavedPanel
        history={history}
        favorites={favorites}
        onSelectWord={handleSelectSavedWord}
        onRemoveHistoryItem={(id) => {
          setHistory((prev) => {
            const next = prev.filter((item) => item.id !== id)
            writeStorageList(STORAGE_KEYS.dictionaryHistory, next)
            return next
          })
        }}
        onClearHistory={() => {
          setHistory([])
          writeStorageList(STORAGE_KEYS.dictionaryHistory, [])
        }}
        onRemoveFavoriteItem={(id) => {
          setFavorites((prev) => {
            const next = prev.filter((item) => item.id !== id)
            writeStorageList(STORAGE_KEYS.dictionaryFavorites, next)
            return next
          })
        }}
        onClearFavorites={() => {
          setFavorites([])
          writeStorageList(STORAGE_KEYS.dictionaryFavorites, [])
        }}
      />
    </section>
  )
}
