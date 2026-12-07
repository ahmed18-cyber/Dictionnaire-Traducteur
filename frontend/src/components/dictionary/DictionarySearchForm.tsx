import type { FormEvent } from 'react'
import type { SupportedLanguageCode } from '../../types/dictionary'
import { isRtlLanguage } from '../../utils/language'
import { LanguageSelect, type SelectOption } from '../common/LanguageSelect'

interface DictionarySearchFormProps {
  word: string
  language: SupportedLanguageCode
  languageOptions: readonly SelectOption[]
  isLoading: boolean
  validationError: string | null
  onWordChange: (value: string) => void
  onLanguageChange: (value: SupportedLanguageCode) => void
  onClear: () => void
  onSubmit: () => void
}

export function DictionarySearchForm({
  word,
  language,
  languageOptions,
  isLoading,
  validationError,
  onWordChange,
  onLanguageChange,
  onClear,
  onSubmit,
}: DictionarySearchFormProps) {
  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()
    onSubmit()
  }

  const rtl = isRtlLanguage(language)

  return (
    <form className="card search-form" onSubmit={handleSubmit} noValidate>
      <div className="search-form__grid">
        <LanguageSelect
          id="dictionary-language"
          label="Langue du mot"
          value={language}
          options={languageOptions}
          disabled={isLoading}
          onChange={(val) => onLanguageChange(val as SupportedLanguageCode)}
        />

        <div className="field-group search-form__word-group">
          <label className="field-label" htmlFor="dictionary-word">
            Mot à rechercher
          </label>
          <input
            id="dictionary-word"
            type="search"
            className={`field-input ${rtl ? 'is-rtl' : ''} ${validationError ? 'field-input--error' : ''}`}
            value={word}
            lang={language}
            dir={rtl ? 'rtl' : 'ltr'}
            maxLength={100}
            placeholder="Ex. : livre, book, كتاب, libro"
            aria-invalid={validationError ? 'true' : 'false'}
            aria-describedby={validationError ? 'dictionary-word-error' : undefined}
            disabled={isLoading}
            onChange={(event) => onWordChange(event.target.value)}
          />
          {validationError ? (
            <p id="dictionary-word-error" className="field-error" role="alert">
              {validationError}
            </p>
          ) : null}
        </div>
      </div>

      <div className="form-actions">
        <button type="submit" className="btn btn--primary" disabled={isLoading}>
          {isLoading ? 'Recherche en cours…' : 'Rechercher'}
        </button>
        <button
          type="button"
          className="btn btn--secondary"
          disabled={isLoading || word.length === 0}
          onClick={onClear}
        >
          Effacer
        </button>
      </div>
    </form>
  )
}
