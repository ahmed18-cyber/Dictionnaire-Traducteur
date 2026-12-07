import type { SupportedLanguageCode } from './dictionary'

export type SourceLanguageCode = SupportedLanguageCode | 'auto'

export interface TranslatorLanguageInfo {
  code: SupportedLanguageCode
  name: string
  native_name: string
  targets: SupportedLanguageCode[]
  verified: boolean
}

export interface TranslatorLanguagesResponse {
  languages: TranslatorLanguageInfo[]
  auto_detect_supported: boolean
}

export interface TranslateRequestPayload {
  text: string
  source_language: SourceLanguageCode
  target_language: SupportedLanguageCode
}

export interface DetectedLanguageInfo {
  language: string
  confidence: number | null
}

export interface TranslateResponse {
  original_text: string
  translated_text: string
  source_language: string
  target_language: string
  detected_language: DetectedLanguageInfo | null
}

export interface DetectRequestPayload {
  text: string
}

export interface DetectResponse {
  text: string
  detected_language: string
  confidence: number | null
  candidates: DetectedLanguageInfo[]
}
