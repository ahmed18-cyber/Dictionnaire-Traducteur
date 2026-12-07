import { useState } from 'react'
import type {
  TranslatorFavoriteItem,
  TranslatorHistoryItem,
} from '../../types/user'
import { getLanguageDisplayLabel, isRtlLanguage } from '../../utils/language'

interface TranslatorSavedPanelProps {
  history: readonly TranslatorHistoryItem[]
  favorites: readonly TranslatorFavoriteItem[]
  onRestoreEntry: (item: TranslatorHistoryItem | TranslatorFavoriteItem) => void
  onRemoveHistoryItem: (id: string) => void
  onClearHistory: () => void
  onRemoveFavoriteItem: (id: string) => void
  onClearFavorites: () => void
}

export function TranslatorSavedPanel({
  history,
  favorites,
  onRestoreEntry,
  onRemoveHistoryItem,
  onClearHistory,
  onRemoveFavoriteItem,
  onClearFavorites,
}: TranslatorSavedPanelProps) {
  const [activeTab, setActiveTab] = useState<'history' | 'favorites'>('history')

  const isHistory = activeTab === 'history'
  const items = isHistory ? history : favorites

  return (
    <section className="card saved-panel" aria-label="Historique et favoris de traduction">
      <div className="saved-panel__header">
        <div className="saved-panel__tabs" role="tablist" aria-label="Traductions enregistrées">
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
            ? 'Vos traductions récentes seront enregistrées ici.'
            : 'Épinglez une traduction en favori pour la réutiliser facilement.'}
        </p>
      ) : (
        <ul className="saved-list saved-list--stack">
          {items.map((item) => {
            const sourceRtl = isRtlLanguage(item.sourceLanguage)
            const targetRtl = isRtlLanguage(item.targetLanguage)
            return (
              <li key={item.id} className="saved-item">
                <button
                  type="button"
                  className="saved-item__trigger"
                  onClick={() => onRestoreEntry(item)}
                >
                  <span className="saved-item__secondary">
                    {getLanguageDisplayLabel(item.sourceLanguage)} →{' '}
                    {getLanguageDisplayLabel(item.targetLanguage)}
                  </span>
                  <span
                    className={`saved-item__primary ${sourceRtl ? 'is-rtl' : ''}`}
                    dir={sourceRtl ? 'rtl' : 'ltr'}
                  >
                    {item.originalText}
                  </span>
                  <span
                    className={`saved-item__secondary ${targetRtl ? 'is-rtl' : ''}`}
                    dir={targetRtl ? 'rtl' : 'ltr'}
                  >
                    {item.translatedText}
                  </span>
                </button>
                <button
                  type="button"
                  className="saved-item__remove"
                  aria-label="Supprimer cette traduction"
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
