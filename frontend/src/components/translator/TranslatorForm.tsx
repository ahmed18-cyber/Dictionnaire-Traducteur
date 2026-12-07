import { useState, type FormEvent } from 'react'
import type { SupportedLanguageCode } from '../../types/dictionary'
import type {
  DetectedLanguageInfo,
  SourceLanguageCode,
} from '../../types/translator'
import { getLanguageDisplayLabel, isRtlLanguage } from '../../utils/language'
import { LanguageSelect, type SelectOption } from '../common/LanguageSelect'

const MAX_TEXT_LENGTH = 5000

interface TranslatorFormProps {
  sourceText: string
  translatedText: string
  sourceLanguage: SourceLanguageCode
  targetLanguage: SupportedLanguageCode
  sourceOptions: readonly SelectOption[]
  targetOptions: readonly SelectOption[]
  detectedLanguage: DetectedLanguageInfo | null
  canSwap: boolean
  isLoading: boolean
  isLanguagesReady: boolean
  isFavorite?: boolean
  validationError: string | null
  onSourceTextChange: (value: string) => void
  onSourceLanguageChange: (value: SourceLanguageCode) => void
  onTargetLanguageChange: (value: SupportedLanguageCode) => void
  onSwapLanguages: () => void
  onToggleFavorite?: () => void
  onClear: () => void
  onSubmit: () => void
}

export function TranslatorForm({
  sourceText,
  translatedText,
  sourceLanguage,
  targetLanguage,
  sourceOptions,
  targetOptions,
  detectedLanguage,
  canSwap,
  isLoading,
  isLanguagesReady,
  isFavorite = false,
  validationError,
  onSourceTextChange,
  onSourceLanguageChange,
  onTargetLanguageChange,
  onSwapLanguages,
  onToggleFavorite,
  onClear,
  onSubmit,
}: TranslatorFormProps) {
  const [copyStatus, setCopyStatus] = useState<'idle' | 'copied' | 'error'>('idle')

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    onSubmit()
  }

  const handleCopy = async () => {
    if (!translatedText) {
      return
    }
    try {
      await navigator.clipboard.writeText(translatedText)
      setCopyStatus('copied')
      window.setTimeout(() => setCopyStatus('idle'), 2000)
    } catch {
      setCopyStatus('error')
      window.setTimeout(() => setCopyStatus('idle'), 3000)
    }
  }

  const sourceDir =
    sourceLanguage === 'auto'
      ? 'auto'
      : isRtlLanguage(sourceLanguage)
        ? 'rtl'
        : 'ltr'
  const targetDir = isRtlLanguage(targetLanguage) ? 'rtl' : 'ltr'
  const controlsDisabled = isLoading || !isLanguagesReady

  return (
    <form className="card translator-form" onSubmit={handleSubmit} noValidate>
      <div className="translator-controls">
        <LanguageSelect
          id="translator-source-language"
          label="Langue source"
          value={sourceLanguage}
          options={sourceOptions}
          disabled={controlsDisabled}
          onChange={(val) => onSourceLanguageChange(val as SourceLanguageCode)}
        />

        <div className="translator-swap-wrapper">
          <button
            type="button"
            className="btn btn--secondary btn--icon"
            disabled={controlsDisabled || !canSwap}
            title={
              canSwap
                ? 'Inverser les langues source et cible'
                : 'L’inversion est disponible lorsque deux langues explicites compatibles sont sélectionnées'
            }
            aria-label="Inverser les langues source et cible"
            onClick={onSwapLanguages}
          >
            ⇄ Inverser
          </button>
        </div>

        <LanguageSelect
          id="translator-target-language"
          label="Langue cible"
          value={targetLanguage}
          options={targetOptions}
          disabled={controlsDisabled}
          onChange={(val) => onTargetLanguageChange(val as SupportedLanguageCode)}
        />
      </div>

      <div className="translator-panes">
        <div className="translator-pane">
          <div className="translator-pane__header">
            <label className="field-label" htmlFor="translator-source-text">
              Texte source
            </label>
            <span className="char-counter" aria-live="off">
              {sourceText.length} / {MAX_TEXT_LENGTH} caractères
            </span>
          </div>
          <textarea
            id="translator-source-text"
            className={`field-textarea ${sourceDir === 'rtl' ? 'is-rtl' : ''} ${validationError ? 'field-input--error' : ''}`}
            rows={6}
            value={sourceText}
            dir={sourceDir}
            lang={sourceLanguage === 'auto' ? undefined : sourceLanguage}
            maxLength={MAX_TEXT_LENGTH}
            placeholder="Saisissez ou collez le texte à traduire…"
            aria-invalid={validationError ? 'true' : 'false'}
            aria-describedby={validationError ? 'translator-text-error' : undefined}
            disabled={controlsDisabled}
            onChange={(event) => onSourceTextChange(event.target.value)}
          />
          {validationError ? (
            <p id="translator-text-error" className="field-error" role="alert">
              {validationError}
            </p>
          ) : null}
        </div>

        <div className="translator-pane">
          <div className="translator-pane__header">
            <label className="field-label" htmlFor="translator-target-text">
              Traduction
            </label>
            {detectedLanguage ? (
              <span className="detected-badge" role="status" aria-live="polite">
                Langue détectée : {getLanguageDisplayLabel(detectedLanguage.language)}
                {detectedLanguage.confidence !== null
                  ? ` (${Math.round(detectedLanguage.confidence)} %)`
                  : ''}
              </span>
            ) : null}
          </div>
          <textarea
            id="translator-target-text"
            className={`field-textarea field-textarea--readonly ${targetDir === 'rtl' ? 'is-rtl' : ''}`}
            rows={6}
            value={translatedText}
            dir={targetDir}
            lang={targetLanguage}
            readOnly
            placeholder="La traduction apparaîtra ici."
          />
          <div className="translator-pane__footer">
            <button
              type="button"
              className="btn btn--secondary btn--sm"
              disabled={!translatedText}
              onClick={() => void handleCopy()}
            >
              {copyStatus === 'copied' ? 'Copié !' : 'Copier la traduction'}
            </button>
            {onToggleFavorite ? (
              <button
                type="button"
                className={`btn btn--secondary btn--sm ${isFavorite ? 'btn--fav-active' : ''}`}
                disabled={!translatedText}
                aria-pressed={isFavorite}
                onClick={onToggleFavorite}
              >
                {isFavorite ? '★ Favori' : '☆ Favori'}
              </button>
            ) : null}
            {copyStatus === 'error' ? (
              <span className="copy-feedback copy-feedback--error" role="status">
                Impossible de copier automatiquement.
              </span>
            ) : null}
          </div>
        </div>
      </div>

      <div className="form-actions">
        <button
          type="submit"
          className="btn btn--primary"
          disabled={controlsDisabled || targetOptions.length === 0}
        >
          {isLoading ? 'Traduction en cours…' : 'Traduire'}
        </button>
        <button
          type="button"
          className="btn btn--secondary"
          disabled={isLoading || (!sourceText && !translatedText)}
          onClick={onClear}
        >
          Effacer tout
        </button>
      </div>
    </form>
  )
}
