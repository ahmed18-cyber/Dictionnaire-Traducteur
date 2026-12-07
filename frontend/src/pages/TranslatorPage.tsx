import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { ErrorBanner } from '../components/common/ErrorBanner'
import type { SelectOption } from '../components/common/LanguageSelect'
import { LoadingState } from '../components/common/LoadingState'
import { TranslatorForm } from '../components/translator/TranslatorForm'
import { TranslatorSavedPanel } from '../components/translator/TranslatorSavedPanel'
import { translatorApi } from '../services/translatorApi'
import { ApiRequestError } from '../types/api'
import type { SupportedLanguageCode } from '../types/dictionary'
import type {
  DetectedLanguageInfo,
  SourceLanguageCode,
  TranslatorLanguageInfo,
} from '../types/translator'
import type {
  TranslatorFavoriteItem,
  TranslatorHistoryItem,
} from '../types/user'
import { readStorageList, STORAGE_KEYS, writeStorageList } from '../utils/storage'

const MAX_TEXT_LENGTH = 5000
const MAX_HISTORY_ITEMS = 15

function buildTranslationId(
  sourceLanguage: string,
  targetLanguage: SupportedLanguageCode,
  originalText: string,
): string {
  return `${sourceLanguage}->${targetLanguage}:${originalText.trim()}`
}

function validateSourceText(value: string): string | null {
  const trimmed = value.trim()
  if (!trimmed) {
    return 'Veuillez saisir un texte à traduire.'
  }
  if (trimmed.length > MAX_TEXT_LENGTH) {
    return 'Le texte ne doit pas dépasser 5 000 caractères.'
  }
  return null
}

interface TranslatorPageProps {
  initialSourceLanguage?: SupportedLanguageCode
}

export function TranslatorPage({
  initialSourceLanguage = 'fr',
}: TranslatorPageProps) {
  const [languages, setLanguages] = useState<TranslatorLanguageInfo[]>([])
  const [autoDetectSupported, setAutoDetectSupported] = useState(false)
  const [isLoadingLanguages, setIsLoadingLanguages] = useState(true)
  const [languagesError, setLanguagesError] = useState<string | null>(null)

  const [sourceLanguage, setSourceLanguage] =
    useState<SourceLanguageCode>(initialSourceLanguage)
  const [targetLanguage, setTargetLanguage] = useState<SupportedLanguageCode>(
    initialSourceLanguage === 'en' ? 'fr' : 'en',
  )
  const [sourceText, setSourceText] = useState('')
  const [translatedText, setTranslatedText] = useState('')
  const [resolvedSourceForResult, setResolvedSourceForResult] = useState<string>(
    initialSourceLanguage,
  )
  const [detectedLanguage, setDetectedLanguage] = useState<DetectedLanguageInfo | null>(null)
  const [validationError, setValidationError] = useState<string | null>(null)
  const [isTranslating, setIsTranslating] = useState(false)
  const [translationError, setTranslationError] = useState<string | null>(null)

  const [history, setHistory] = useState<TranslatorHistoryItem[]>(() =>
    readStorageList<TranslatorHistoryItem>(STORAGE_KEYS.translatorHistory),
  )
  const [favorites, setFavorites] = useState<TranslatorFavoriteItem[]>(() =>
    readStorageList<TranslatorFavoriteItem>(STORAGE_KEYS.translatorFavorites),
  )

  const translateAbortRef = useRef<AbortController | null>(null)

  const applyLanguagesResponse = useCallback(
    (response: Awaited<ReturnType<typeof translatorApi.getLanguages>>) => {
      setLanguages(response.languages)
      setAutoDetectSupported(response.auto_detect_supported)

      if (response.languages.length > 0) {
        const defaultSource =
          response.languages.find((item) => item.code === initialSourceLanguage) ??
          response.languages.find((item) => item.code === 'fr') ??
          response.languages[0]
        const preferredTarget: SupportedLanguageCode =
          defaultSource.code === 'en' ? 'fr' : 'en'
        const defaultTarget =
          defaultSource.targets.find((code) => code === preferredTarget) ??
          defaultSource.targets[0] ??
          response.languages.find((item) => item.code !== defaultSource.code)?.code

        setSourceLanguage(defaultSource.code)
        if (defaultTarget) {
          setTargetLanguage(defaultTarget)
        }
      } else {
        setLanguagesError(
          'Aucune paire de langues n’a pu être vérifiée auprès du service de traduction.',
        )
      }
    },
    [initialSourceLanguage],
  )

  const handleLanguagesError = useCallback((error: unknown) => {
    if (error instanceof DOMException && error.name === 'AbortError') {
      return
    }
    setLanguages([])
    if (error instanceof ApiRequestError) {
      setLanguagesError(error.message)
    } else {
      setLanguagesError(
        'Impossible de charger les paires de langues vérifiées depuis le serveur.',
      )
    }
  }, [])

  const retryLoadLanguages = () => {
    setIsLoadingLanguages(true)
    setLanguagesError(null)
    translatorApi
      .getLanguages()
      .then(applyLanguagesResponse)
      .catch(handleLanguagesError)
      .finally(() => {
        setIsLoadingLanguages(false)
      })
  }

  useEffect(() => {
    const controller = new AbortController()
    translatorApi
      .getLanguages(controller.signal)
      .then(applyLanguagesResponse)
      .catch(handleLanguagesError)
      .finally(() => {
        if (!controller.signal.aborted) {
          setIsLoadingLanguages(false)
        }
      })

    return () => {
      controller.abort()
    }
  }, [applyLanguagesResponse, handleLanguagesError])

  useEffect(() => {
    return () => {
      translateAbortRef.current?.abort()
    }
  }, [])

  const languageByCode = useMemo(() => {
    return new Map(languages.map((item) => [item.code, item]))
  }, [languages])

  const sourceOptions: readonly SelectOption[] = useMemo(() => {
    if (languages.length === 0) {
      return []
    }
    const list: SelectOption[] = languages.map((item) => ({
      value: item.code,
      label: item.native_name,
    }))
    if (autoDetectSupported) {
      return [{ value: 'auto', label: 'Détection automatique' }, ...list]
    }
    return list
  }, [languages, autoDetectSupported])

  const targetOptions: readonly SelectOption[] = useMemo(() => {
    if (languages.length === 0) {
      return []
    }
    if (sourceLanguage === 'auto') {
      const availableTargetCodes = new Set(languages.flatMap((item) => item.targets))
      return languages
        .filter((item) => availableTargetCodes.has(item.code))
        .map((item) => ({
          value: item.code,
          label: item.native_name,
        }))
    }
    const sourceInfo = languageByCode.get(sourceLanguage)
    if (!sourceInfo) {
      return []
    }
    return sourceInfo.targets
      .map((code) => languageByCode.get(code))
      .filter((item): item is TranslatorLanguageInfo => item !== undefined)
      .map((item) => ({
        value: item.code,
        label: item.native_name,
      }))
  }, [languages, languageByCode, sourceLanguage])

  const canSwap = useMemo(() => {
    if (sourceLanguage === 'auto') {
      return false
    }
    const targetInfo = languageByCode.get(targetLanguage)
    return Boolean(targetInfo && targetInfo.targets.includes(sourceLanguage))
  }, [languageByCode, sourceLanguage, targetLanguage])

  const handleSourceLanguageChange = (nextSource: SourceLanguageCode) => {
    setSourceLanguage(nextSource)
    setDetectedLanguage(null)
    setTranslationError(null)

    if (nextSource === 'auto') {
      return
    }
    const info = languageByCode.get(nextSource)
    if (info && !info.targets.includes(targetLanguage) && info.targets.length > 0) {
      setTargetLanguage(info.targets[0])
    }
  }

  const handleTargetLanguageChange = (nextTarget: SupportedLanguageCode) => {
    setTargetLanguage(nextTarget)
    setTranslationError(null)
  }

  const handleSwapLanguages = () => {
    if (!canSwap || sourceLanguage === 'auto') {
      return
    }
    const previousSource = sourceLanguage
    const previousTarget = targetLanguage
    setSourceLanguage(previousTarget)
    setTargetLanguage(previousSource)
    setDetectedLanguage(null)
    setTranslationError(null)
    if (translatedText) {
      setSourceText(translatedText)
      setTranslatedText('')
    }
  }

  const recordHistory = (
    original: string,
    translated: string,
    resolvedSource: string,
    target: SupportedLanguageCode,
  ) => {
    const id = buildTranslationId(resolvedSource, target, original)
    const entry: TranslatorHistoryItem = {
      id,
      originalText: original,
      translatedText: translated,
      sourceLanguage: resolvedSource,
      targetLanguage: target,
      timestamp: Date.now(),
    }
    setHistory((prev) => {
      const next = [entry, ...prev.filter((item) => item.id !== id)].slice(
        0,
        MAX_HISTORY_ITEMS,
      )
      writeStorageList(STORAGE_KEYS.translatorHistory, next)
      return next
    })
  }

  const performTranslation = async () => {
    translateAbortRef.current?.abort()
    const controller = new AbortController()
    translateAbortRef.current = controller

    setIsTranslating(true)
    setTranslationError(null)

    try {
      const response = await translatorApi.translate(
        {
          text: sourceText.trim(),
          source_language: sourceLanguage,
          target_language: targetLanguage,
        },
        controller.signal,
      )
      setTranslatedText(response.translated_text)
      setDetectedLanguage(response.detected_language)
      setResolvedSourceForResult(response.source_language)
      recordHistory(
        response.original_text,
        response.translated_text,
        response.source_language,
        targetLanguage,
      )
    } catch (error) {
      if (error instanceof DOMException && error.name === 'AbortError') {
        return
      }
      setTranslatedText('')
      setDetectedLanguage(null)
      if (error instanceof ApiRequestError) {
        setTranslationError(error.message)
      } else {
        setTranslationError('Une erreur inattendue est survenue lors de la traduction.')
      }
    } finally {
      if (translateAbortRef.current === controller) {
        setIsTranslating(false)
      }
    }
  }

  const handleSubmit = () => {
    const validation = validateSourceText(sourceText)
    if (validation) {
      setValidationError(validation)
      return
    }
    setValidationError(null)
    void performTranslation()
  }

  const handleClear = () => {
    translateAbortRef.current?.abort()
    setSourceText('')
    setTranslatedText('')
    setDetectedLanguage(null)
    setValidationError(null)
    setTranslationError(null)
    setIsTranslating(false)
  }

  const currentTranslationId = translatedText
    ? buildTranslationId(resolvedSourceForResult, targetLanguage, sourceText)
    : null
  const isCurrentFavorite = currentTranslationId
    ? favorites.some((item) => item.id === currentTranslationId)
    : false

  const handleToggleFavorite = () => {
    if (!translatedText || !sourceText.trim()) {
      return
    }
    const trimmedSource = sourceText.trim()
    const id = buildTranslationId(
      resolvedSourceForResult,
      targetLanguage,
      trimmedSource,
    )
    setFavorites((prev) => {
      const exists = prev.some((item) => item.id === id)
      const next = exists
        ? prev.filter((item) => item.id !== id)
        : [
            {
              id,
              originalText: trimmedSource,
              translatedText,
              sourceLanguage: resolvedSourceForResult,
              targetLanguage,
              savedAt: Date.now(),
            },
            ...prev,
          ]
      writeStorageList(STORAGE_KEYS.translatorFavorites, next)
      return next
    })
  }

  const handleRestoreEntry = (
    item: TranslatorHistoryItem | TranslatorFavoriteItem,
  ) => {
    const nextSource =
      item.sourceLanguage === 'auto' || languageByCode.has(item.sourceLanguage as SupportedLanguageCode)
        ? (item.sourceLanguage as SourceLanguageCode)
        : sourceLanguage
    setSourceLanguage(nextSource)
    setTargetLanguage(item.targetLanguage)
    setSourceText(item.originalText)
    setTranslatedText(item.translatedText)
    setResolvedSourceForResult(item.sourceLanguage)
    setDetectedLanguage(null)
    setValidationError(null)
    setTranslationError(null)
  }

  const isLanguagesReady = !isLoadingLanguages && !languagesError && languages.length > 0

  return (
    <section className="page-section" aria-labelledby="translator-heading">
      <div className="page-intro">
        <h2 id="translator-heading" className="page-title">
          Traducteur multilingue
        </h2>
        <p className="page-description">
          Traduisez un texte entre les paires de langues vérifiées par le serveur
          (français, anglais, arabe et espagnol), avec détection automatique lorsque
          disponible.
        </p>
      </div>

      {isLoadingLanguages ? (
        <LoadingState message="Vérification des langues disponibles auprès du serveur…" />
      ) : null}

      {!isLoadingLanguages && languagesError ? (
        <ErrorBanner
          title="Service de traduction indisponible"
          message={languagesError}
          onRetry={retryLoadLanguages}
        />
      ) : null}

      <TranslatorForm
        sourceText={sourceText}
        translatedText={translatedText}
        sourceLanguage={sourceLanguage}
        targetLanguage={targetLanguage}
        sourceOptions={sourceOptions}
        targetOptions={targetOptions}
        detectedLanguage={detectedLanguage}
        canSwap={canSwap}
        isLoading={isTranslating}
        isLanguagesReady={isLanguagesReady}
        isFavorite={isCurrentFavorite}
        validationError={validationError}
        onSourceTextChange={(value) => {
          setSourceText(value)
          if (validationError) {
            setValidationError(null)
          }
        }}
        onSourceLanguageChange={handleSourceLanguageChange}
        onTargetLanguageChange={handleTargetLanguageChange}
        onSwapLanguages={handleSwapLanguages}
        onToggleFavorite={handleToggleFavorite}
        onClear={handleClear}
        onSubmit={handleSubmit}
      />

      {isTranslating ? (
        <LoadingState message="Traduction du texte en cours…" />
      ) : null}

      {!isTranslating && translationError ? (
        <ErrorBanner
          title="Traduction impossible"
          message={translationError}
          onRetry={sourceText.trim() && isLanguagesReady ? handleSubmit : undefined}
        />
      ) : null}

      <TranslatorSavedPanel
        history={history}
        favorites={favorites}
        onRestoreEntry={handleRestoreEntry}
        onRemoveHistoryItem={(id) => {
          setHistory((prev) => {
            const next = prev.filter((item) => item.id !== id)
            writeStorageList(STORAGE_KEYS.translatorHistory, next)
            return next
          })
        }}
        onClearHistory={() => {
          setHistory([])
          writeStorageList(STORAGE_KEYS.translatorHistory, [])
        }}
        onRemoveFavoriteItem={(id) => {
          setFavorites((prev) => {
            const next = prev.filter((item) => item.id !== id)
            writeStorageList(STORAGE_KEYS.translatorFavorites, next)
            return next
          })
        }}
        onClearFavorites={() => {
          setFavorites([])
          writeStorageList(STORAGE_KEYS.translatorFavorites, [])
        }}
      />
    </section>
  )
}
