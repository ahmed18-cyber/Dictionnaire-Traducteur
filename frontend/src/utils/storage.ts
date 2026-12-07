const STORAGE_KEYS = {
  dictionaryHistory: 'dt_dictionary_history_v1',
  dictionaryFavorites: 'dt_dictionary_favorites_v1',
  translatorHistory: 'dt_translator_history_v1',
  translatorFavorites: 'dt_translator_favorites_v1',
} as const

export function readStorageList<T>(key: string): T[] {
  try {
    const raw = window.localStorage.getItem(key)
    if (!raw) {
      return []
    }
    const parsed: unknown = JSON.parse(raw)
    return Array.isArray(parsed) ? (parsed as T[]) : []
  } catch {
    return []
  }
}

export function writeStorageList<T>(key: string, items: readonly T[]): void {
  try {
    window.localStorage.setItem(key, JSON.stringify(items))
  } catch {
    // Ignore storage quota or private-mode restrictions gracefully.
  }
}

export { STORAGE_KEYS }
