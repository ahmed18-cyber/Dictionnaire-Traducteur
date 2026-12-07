import type { SupportedLanguageCode } from '../types/dictionary'

export interface DictionaryHistoryItem {
  id: string
  word: string
  language: SupportedLanguageCode
  languageLabel: string
  partOfSpeech: string | null
  timestamp: number
}

export interface DictionaryFavoriteItem {
  id: string
  word: string
  language: SupportedLanguageCode
  languageLabel: string
  partOfSpeech: string | null
  savedAt: number
}

export interface TranslatorHistoryItem {
  id: string
  originalText: string
  translatedText: string
  sourceLanguage: string
  targetLanguage: SupportedLanguageCode
  timestamp: number
}

export interface TranslatorFavoriteItem {
  id: string
  originalText: string
  translatedText: string
  sourceLanguage: string
  targetLanguage: SupportedLanguageCode
  savedAt: number
}
