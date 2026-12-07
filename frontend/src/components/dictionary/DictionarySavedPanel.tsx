import { useState } from 'react'
import type { SupportedLanguageCode } from '../../types/dictionary'
import type {
  DictionaryFavoriteItem,
  DictionaryHistoryItem,
} from '../../types/user'
import { isRtlLanguage } from '../../utils/language'

interface DictionarySavedPanelProps {
  history: readonly DictionaryHistoryItem[]
  favorites: readonly DictionaryFavoriteItem[]
  onSelectWord: (language: SupportedLanguageCode, word: string) => void
  onRemoveHistoryItem: (id: string) => void
  onClearHistory: () => void
  onRemoveFavoriteItem: (id: string) => void
  onClearFavorites: () => void
}

export function DictionarySavedPanel({
  history,
  favorites,
  onSelectWord,
  onRemoveHistoryItem,
  onClearHistory,
  onRemoveFavoriteItem,
  onClearFavorites,
}: DictionarySavedPanelProps) {
  const [activeTab, setActiveTab] = useState<'history' | 'favorites'>('history')

  const isHistory = activeTab === 'history'
  const items = isHistory ? history : favorites

  return (
    <section className="card saved-panel" aria-label="Historique et favoris du dictionnaire">
      <div className="saved-panel__header">
        <div className="saved-panel__tabs" role="tablist" aria-label="Listes enregistrées">
          <button
            type="button"
            role="tab"
            aria-selected={isHistory}
            className={`saved-panel__tab ${isHistory ? 'is-active' : ''}`}
            onClick={() => setActiveTab('history')}
          >
            Historique ({history.length})
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={!isHistory}
            className={`saved-panel__tab ${!isHistory ? 'is-active' : ''}`}
            onClick={() => setActiveTab('favorites')}
          >
            Favoris ({favorites.length})
          </button>
        </div>

        {items.length > 0 ? (
          <button
            type="button"
            className="btn btn--secondary btn--sm"
            onClick={isHistory ? onClearHistory : onClearFavorites}
          >
            {isHistory ? 'Vider l’historique' : 'Vider les favoris'}
          </button>
        ) : null}
      </div>

      {items.length === 0 ? (
        <p className="saved-panel__empty">
          {isHistory
            ? 'Vos recherches récentes apparaîtront ici automatiquement.'
            : 'Ajoutez un mot aux favoris depuis ses résultats pour le retrouver rapidement.'}
        </p>
      ) : (
        <ul className="saved-list">
          {items.map((item) => {
            const rtl = isRtlLanguage(item.language)
            return (
              <li key={item.id} className="saved-item">
                <button
                  type="button"
                  className="saved-item__trigger"
                  onClick={() => onSelectWord(item.language, item.word)}
                >
                  <span
                    className={`saved-item__primary ${rtl ? 'is-rtl' : ''}`}
                    lang={item.language}
                    dir={rtl ? 'rtl' : 'ltr'}
                  >
                    {item.word}
                  </span>
                  <span className="saved-item__secondary">
                    {item.languageLabel}
                    {item.partOfSpeech ? ` • ${item.partOfSpeech}` : ''}
                  </span>
                </button>
                <button
                  type="button"
                  className="saved-item__remove"
                  aria-label={`Supprimer ${item.word}`}
                  title="Supprimer"
                  onClick={() =>
                    isHistory
                      ? onRemoveHistoryItem(item.id)
                      : onRemoveFavoriteItem(item.id)
                  }
                >
                  ×
                </button>
              </li>
            )
          })}
        </ul>
      )}
    </section>
  )
}
