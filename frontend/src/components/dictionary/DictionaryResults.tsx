import { useState } from 'react'
import type {
  DictionaryEntryItem,
  DictionaryLookupResponse,
  SenseItem,
  SupportedLanguageCode,
  TranslationItem,
} from '../../types/dictionary'
import { getLanguageDisplayLabel, isRtlLanguage } from '../../utils/language'

const INITIAL_VISIBLE_SENSES = 3
const INITIAL_VISIBLE_EXAMPLES = 2
const SUPPORTED_TRANSLATION_CODES: readonly SupportedLanguageCode[] = [
  'fr',
  'en',
  'ar',
  'es',
]

interface DictionaryResultsProps {
  results: DictionaryLookupResponse
  isFavorite?: boolean
  onToggleFavorite?: () => void
}

interface GroupedTranslationGroup {
  languageCode: SupportedLanguageCode
  languageLabel: string
  words: string[]
}

function groupRelevantTranslations(
  translations: readonly TranslationItem[],
  excludedLanguageCode: string,
): GroupedTranslationGroup[] {
  const excluded = excludedLanguageCode.trim().toLowerCase()
  const byLanguage = new Map<SupportedLanguageCode, string[]>()

  for (const item of translations) {
    const code = item.language_code.trim().toLowerCase()
    if (
      code === excluded ||
      !SUPPORTED_TRANSLATION_CODES.includes(code as SupportedLanguageCode)
    ) {
      continue
    }
    const langCode = code as SupportedLanguageCode
    const word = item.word.trim()
    if (!word) {
      continue
    }
    const existing = byLanguage.get(langCode) ?? []
    if (!existing.includes(word)) {
      existing.push(word)
      byLanguage.set(langCode, existing)
    }
  }

  const groups: GroupedTranslationGroup[] = []
  for (const code of SUPPORTED_TRANSLATION_CODES) {
    const words = byLanguage.get(code)
    if (words && words.length > 0) {
      groups.push({
        languageCode: code,
        languageLabel: getLanguageDisplayLabel(code),
        words,
      })
    }
  }

  return groups
}

function SenseBlock({
  sense,
  index,
  searchedLanguageCode,
}: {
  sense: SenseItem
  index: number
  searchedLanguageCode: string
}) {
  const [showAllExamples, setShowAllExamples] = useState(false)
  const [showQuotes, setShowQuotes] = useState(false)

  const hasMoreExamples = sense.examples.length > INITIAL_VISIBLE_EXAMPLES
  const visibleExamples = showAllExamples
    ? sense.examples
    : sense.examples.slice(0, INITIAL_VISIBLE_EXAMPLES)
  const remainingExamplesCount = sense.examples.length - INITIAL_VISIBLE_EXAMPLES

  const groupedTranslations = groupRelevantTranslations(
    sense.translations,
    searchedLanguageCode,
  )

  return (
    <li className="sense-item">
      <div className="sense-item__header">
        <span className="sense-item__index">{index + 1}.</span>
        <div className="sense-item__body">
          <p className="sense-item__definition">{sense.definition}</p>

          {sense.tags.length > 0 ? (
            <div className="tag-list" aria-label="Précisions grammaticales">
              {sense.tags.map((tag, idx) => (
                <span key={`${tag}-${idx}`} className="tag-chip tag-chip--subtle">
                  {tag}
                </span>
              ))}
            </div>
          ) : null}

          {sense.examples.length > 0 ? (
            <div className="sense-subsection">
              <h5 className="subsection-title">Exemples</h5>
              <ul className="example-list">
                {visibleExamples.map((example, idx) => (
                  <li key={idx} className="example-list__item">
                    « {example} »
                  </li>
                ))}
              </ul>
              {hasMoreExamples ? (
                <div>
                  <button
                    type="button"
                    className="disclosure-btn"
                    aria-expanded={showAllExamples}
                    onClick={() => setShowAllExamples((prev) => !prev)}
                  >
                    {showAllExamples
                      ? 'Masquer les exemples supplémentaires'
                      : `Afficher plus d’exemples (+${remainingExamplesCount})`}
                  </button>
                </div>
              ) : null}
            </div>
          ) : null}

          {sense.quotes.length > 0 ? (
            <div className="sense-subsection">
              <div>
                <button
                  type="button"
                  className="disclosure-btn"
                  aria-expanded={showQuotes}
                  onClick={() => setShowQuotes((prev) => !prev)}
                >
                  {showQuotes
                    ? 'Masquer les citations'
                    : `Afficher les citations (${sense.quotes.length})`}
                </button>
              </div>
              {showQuotes ? (
                <ul className="quote-list">
                  {sense.quotes.map((quote, idx) => (
                    <li key={idx} className="quote-list__item">
                      <blockquote>« {quote.text} »</blockquote>
                      {quote.reference ? (
                        <cite className="quote-list__ref">{quote.reference}</cite>
                      ) : null}
                    </li>
                  ))}
                </ul>
              ) : null}
            </div>
          ) : null}

          {sense.synonyms.length > 0 ? (
            <div className="sense-subsection">
              <h5 className="subsection-title">Synonymes</h5>
              <div className="tag-list">
                {sense.synonyms.map((syn, idx) => (
                  <span key={`${syn}-${idx}`} className="tag-chip">
                    {syn}
                  </span>
                ))}
              </div>
            </div>
          ) : null}

          {sense.antonyms.length > 0 ? (
            <div className="sense-subsection">
              <h5 className="subsection-title">Antonymes</h5>
              <div className="tag-list">
                {sense.antonyms.map((ant, idx) => (
                  <span key={`${ant}-${idx}`} className="tag-chip tag-chip--outline">
                    {ant}
                  </span>
                ))}
              </div>
            </div>
          ) : null}

          {groupedTranslations.length > 0 ? (
            <div className="sense-subsection">
              <h5 className="subsection-title">Traductions associées</h5>
              <div className="translation-groups">
                {groupedTranslations.map((group) => {
                  const rtl = isRtlLanguage(group.languageCode)
                  return (
                    <div key={group.languageCode} className="translation-group">
                      <span className="translation-group__lang">
                        {group.languageLabel}
                      </span>
                      <ul
                        className={`translation-group__list ${rtl ? 'is-rtl' : ''}`}
                        lang={group.languageCode}
                        dir={rtl ? 'rtl' : 'ltr'}
                      >
                        {group.words.map((word, idx) => (
                          <li key={`${word}-${idx}`} className="translation-group__item">
                            {word}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )
                })}
              </div>
            </div>
          ) : null}

          {sense.subsenses.length > 0 ? (
            <div className="sense-subsection">
              <h5 className="subsection-title">Sous-sens</h5>
              <ol className="subsense-list">
                {sense.subsenses.map((sub, subIdx) => (
                  <SenseBlock
                    key={subIdx}
                    sense={sub}
                    index={subIdx}
                    searchedLanguageCode={searchedLanguageCode}
                  />
                ))}
              </ol>
            </div>
          ) : null}
        </div>
      </div>
    </li>
  )
}

function EntryCard({
  entry,
  isRtl,
  langCode,
}: {
  entry: DictionaryEntryItem
  isRtl: boolean
  langCode: string
}) {
  const [showAllSenses, setShowAllSenses] = useState(false)

  const hasMoreSenses = entry.senses.length > INITIAL_VISIBLE_SENSES
  const visibleSenses = showAllSenses
    ? entry.senses
    : entry.senses.slice(0, INITIAL_VISIBLE_SENSES)
  const remainingSensesCount = entry.senses.length - INITIAL_VISIBLE_SENSES

  return (
    <article className="card entry-card">
      {entry.part_of_speech ? (
        <div className="entry-card__header">
          <span className="pos-badge">{entry.part_of_speech}</span>
        </div>
      ) : null}

      {entry.pronunciations.length > 0 ? (
        <div className="entry-section">
          <h4 className="entry-section__title">Prononciation</h4>
          <ul className="pronunciation-list">
            {entry.pronunciations.map((pron, idx) => (
              <li key={idx} className="pronunciation-item">
                <span className="pronunciation-item__text">{pron.text}</span>
                {pron.type ? (
                  <span className="pronunciation-item__type">{pron.type.toUpperCase()}</span>
                ) : null}
                {pron.tags.length > 0 ? (
                  <span className="pronunciation-item__tags">
                    ({pron.tags.join(', ')})
                  </span>
                ) : null}
              </li>
            ))}
          </ul>
        </div>
      ) : null}

      {entry.forms.length > 0 ? (
        <div className="entry-section">
          <h4 className="entry-section__title">Formes du mot</h4>
          <ul className="forms-list">
            {entry.forms.map((form, idx) => (
              <li key={`${form.word}-${idx}`} className="form-chip">
                <span
                  className="form-chip__word"
                  lang={langCode}
                  dir={isRtl ? 'rtl' : 'ltr'}
                >
                  {form.word}
                </span>
                {form.tags.length > 0 ? (
                  <span className="form-chip__tags">({form.tags.join(', ')})</span>
                ) : null}
              </li>
            ))}
          </ul>
        </div>
      ) : null}

      {entry.senses.length > 0 ? (
        <div className="entry-section">
          <h4 className="entry-section__title">Définitions</h4>
          <ol className="sense-list">
            {visibleSenses.map((sense, idx) => (
              <SenseBlock
                key={idx}
                sense={sense}
                index={idx}
                searchedLanguageCode={langCode}
              />
            ))}
          </ol>
          {hasMoreSenses ? (
            <div className="entry-section__actions">
              <button
                type="button"
                className="btn btn--secondary btn--sm"
                aria-expanded={showAllSenses}
                onClick={() => setShowAllSenses((prev) => !prev)}
              >
                {showAllSenses
                  ? 'Réduire les définitions'
                  : `Afficher toutes les définitions (+${remainingSensesCount})`}
              </button>
            </div>
          ) : null}
        </div>
      ) : null}

      {entry.synonyms.length > 0 ? (
        <div className="entry-section">
          <h4 className="entry-section__title">Synonymes généraux</h4>
          <div className="tag-list">
            {entry.synonyms.map((syn, idx) => (
              <span key={`${syn}-${idx}`} className="tag-chip">
                {syn}
              </span>
            ))}
          </div>
        </div>
      ) : null}

      {entry.antonyms.length > 0 ? (
        <div className="entry-section">
          <h4 className="entry-section__title">Antonymes généraux</h4>
          <div className="tag-list">
            {entry.antonyms.map((ant, idx) => (
              <span key={`${ant}-${idx}`} className="tag-chip tag-chip--outline">
                {ant}
              </span>
            ))}
          </div>
        </div>
      ) : null}
    </article>
  )
}

export function DictionaryResults({
  results,
  isFavorite = false,
  onToggleFavorite,
}: DictionaryResultsProps) {
  const rtl = isRtlLanguage(results.language.code)
  const { attribution } = results

  return (
    <section className="results-section" aria-label="Résultats du dictionnaire">
      <div className="card results-header">
        <div className="results-header__title-row">
          <h3
            className={`results-word ${rtl ? 'is-rtl' : ''}`}
            lang={results.language.code}
            dir={rtl ? 'rtl' : 'ltr'}
          >
            {results.word}
          </h3>
          <span className="language-badge">{results.language.native_name}</span>
        </div>
        <div className="results-header__actions">
          <p className="results-meta">
            {results.entries.length}{' '}
            {results.entries.length > 1 ? 'entrées trouvées' : 'entrée trouvée'}
          </p>
          {onToggleFavorite ? (
            <button
              type="button"
              className={`btn btn--secondary btn--sm ${isFavorite ? 'btn--fav-active' : ''}`}
              aria-pressed={isFavorite}
              onClick={onToggleFavorite}
            >
              {isFavorite ? '★ Favori' : '☆ Ajouter aux favoris'}
            </button>
          ) : null}
        </div>
      </div>

      <div className="entries-stack">
        {results.entries.map((entry, idx) => (
          <EntryCard
            key={`${results.language.code}-${results.word}-${idx}`}
            entry={entry}
            isRtl={rtl}
            langCode={results.language.code}
          />
        ))}
      </div>

      <aside className="attribution-box" aria-label="Source et licence">
        <p className="attribution-box__text">
          Données issues de{' '}
          {attribution.source_url ? (
            <a href={attribution.source_url} target="_blank" rel="noreferrer">
              {attribution.source_name}
            </a>
          ) : (
            attribution.source_name
          )}{' '}
          via{' '}
          <a href={attribution.provider_url} target="_blank" rel="noreferrer">
            {attribution.provider}
          </a>{' '}
          — Licence{' '}
          <a href={attribution.license_url} target="_blank" rel="noreferrer">
            {attribution.license_name}
          </a>
          .
        </p>
      </aside>
    </section>
  )
}
