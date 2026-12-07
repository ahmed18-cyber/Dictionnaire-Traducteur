import { apiFetch } from './apiClient'
import type {
  DetectRequestPayload,
  DetectResponse,
  TranslateRequestPayload,
  TranslateResponse,
  TranslatorLanguagesResponse,
} from '../types/translator'

export const translatorApi = {
  getLanguages(signal?: AbortSignal): Promise<TranslatorLanguagesResponse> {
    return apiFetch<TranslatorLanguagesResponse>('/api/v1/translator/languages', {
      method: 'GET',
      signal,
    })
  },

  translate(
    payload: TranslateRequestPayload,
    signal?: AbortSignal,
  ): Promise<TranslateResponse> {
    return apiFetch<TranslateResponse>('/api/v1/translator/translate', {
      method: 'POST',
      body: JSON.stringify(payload),
      signal,
    })
  },

  detect(
    payload: DetectRequestPayload,
    signal?: AbortSignal,
  ): Promise<DetectResponse> {
    return apiFetch<DetectResponse>('/api/v1/translator/detect', {
      method: 'POST',
      body: JSON.stringify(payload),
      signal,
    })
  },
}
