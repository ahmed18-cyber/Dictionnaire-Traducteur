export type SupportedLanguageCode = 'fr' | 'en' | 'ar' | 'es'

export interface AttributionInfo {
  provider: string
  provider_url: string
  source_name: string
  source_url: string | null
  license_name: string
  license_url: string
  attribution_text: string
}

export interface DictionaryLanguageInfo {
  code: SupportedLanguageCode
  name: string
  native_name: string
  word_count: number | null
  verified: boolean
}

export interface SupportedDictionaryLanguagesResponse {
  languages: DictionaryLanguageInfo[]
  attribution: AttributionInfo
}

export interface PronunciationItem {
  type: string | null
  text: string
  tags: string[]
}

export interface WordFormItem {
  word: string
  tags: string[]
}

export interface QuoteItem {
  text: string
  reference: string | null
}

export interface TranslationItem {
  language_code: string
  language_name: string
  word: string
}

export interface SenseItem {
  definition: string
  tags: string[]
  examples: string[]
  quotes: QuoteItem[]
  synonyms: string[]
  antonyms: string[]
  translations: TranslationItem[]
  subsenses: SenseItem[]
}

export interface DictionaryEntryItem {
  language_code: string
  language_name: string
  part_of_speech: string | null
  pronunciations: PronunciationItem[]
  forms: WordFormItem[]
  senses: SenseItem[]
  synonyms: string[]
  antonyms: string[]
}

export interface DictionaryLookupResponse {
  word: string
  language: DictionaryLanguageInfo
  entries: DictionaryEntryItem[]
  attribution: AttributionInfo
}
