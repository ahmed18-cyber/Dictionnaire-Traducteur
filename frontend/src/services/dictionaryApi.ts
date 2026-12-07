import { apiFetch } from './apiClient'
import type {
  DictionaryLookupResponse,
  SupportedDictionaryLanguagesResponse,
  SupportedLanguageCode,
} from '../types/dictionary'

export const dictionaryApi = {
  getLanguages(signal?: AbortSignal): Promise<SupportedDictionaryLanguagesResponse> {
    return apiFetch<SupportedDictionaryLanguagesResponse>('/api/v1/dictionary/languages', {
      method: 'GET',
      signal,
    })
  },

  lookupWord(
    language: SupportedLanguageCode,
    word: string,
    signal?: AbortSignal,
  ): Promise<DictionaryLookupResponse> {
    const encodedLanguage = encodeURIComponent(language)
    const encodedWord = encodeURIComponent(word.trim())
    return apiFetch<DictionaryLookupResponse>(
      `/api/v1/dictionary/${encodedLanguage}/${encodedWord}?include_translations=true`,
      {
        method: 'GET',
        signal,
      },
    )
  },
}
