import type { SupportedLanguageCode } from '../types/dictionary'

export interface LanguageOption {
  code: SupportedLanguageCode
  label: string
}

export const DEFAULT_DICTIONARY_LANGUAGES: readonly LanguageOption[] = [
  { code: 'fr', label: 'Français' },
  { code: 'en', label: 'English' },
  { code: 'ar', label: 'العربية' },
  { code: 'es', label: 'Español' },
] as const

const LANGUAGE_LABELS: Record<string, string> = {
  fr: 'Français',
  en: 'English',
  ar: 'العربية',
  es: 'Español',
  auto: 'Détection automatique',
}

export function isRtlLanguage(code: string): boolean {
  return code.trim().toLowerCase() === 'ar'
}

export function getLanguageDisplayLabel(code: string, fallbackName?: string): string {
  const normalized = code.trim().toLowerCase()
  return LANGUAGE_LABELS[normalized] ?? fallbackName ?? code.toUpperCase()
}
