import { env } from '../config/env'
import { ApiRequestError, type ApiErrorDetail } from '../types/api'

const ERROR_MESSAGES_FR: Record<string, string> = {
  unsupported_language: 'La langue sélectionnée n’est pas prise en charge.',
  invalid_word: 'Veuillez saisir un mot valide contenant au moins une lettre.',
  word_not_found: 'Aucun résultat trouvé pour ce mot dans la langue sélectionnée.',
  invalid_text: 'Veuillez saisir un texte valide (entre 1 et 5 000 caractères).',
  unsupported_language_pair:
    'Cette combinaison de langues source et cible n’est pas disponible.',
  language_detection_failed:
    'Impossible de détecter automatiquement la langue de ce texte.',
  provider_timeout:
    'Le service distant met trop de temps à répondre. Veuillez réessayer.',
  provider_unavailable:
    'Le service fournisseur est momentanément indisponible. Veuillez réessayer plus tard.',
  provider_rate_limited:
    'Trop de requêtes ont été envoyées. Veuillez patienter quelques instants avant de réessayer.',
  provider_auth_error:
    'Le service de traduction a refusé l’authentification côté serveur.',
  provider_error:
    'Une erreur est survenue lors de la communication avec le service distant.',
}

function getFrenchErrorMessage(code: string, status: number): string {
  if (code in ERROR_MESSAGES_FR) {
    return ERROR_MESSAGES_FR[code]
  }
  if (status === 404) {
    return 'La ressource demandée est introuvable.'
  }
  if (status === 400 || status === 422) {
    return 'Les données envoyées ne sont pas valides.'
  }
  if (status >= 500) {
    return 'Le serveur a rencontré une erreur interne. Veuillez réessayer.'
  }
  return 'Une erreur inattendue est survenue.'
}

export async function apiFetch<T>(
  path: string,
  options: RequestInit = {},
): Promise<T> {
  const url = `${env.apiBaseUrl}${path}`

  let response: Response
  try {
    response = await fetch(url, {
      ...options,
      headers: {
        Accept: 'application/json',
        ...(options.body ? { 'Content-Type': 'application/json' } : {}),
        ...options.headers,
      },
    })
  } catch (error) {
    if (error instanceof DOMException && error.name === 'AbortError') {
      throw error
    }
    throw new ApiRequestError(
      0,
      'network_error',
      'Impossible de contacter le serveur. Vérifiez que le backend FastAPI est démarré.',
    )
  }

  if (!response.ok) {
    let errorCode = 'http_error'
    try {
      const payload = (await response.json()) as { detail?: ApiErrorDetail | string }
      if (payload?.detail && typeof payload.detail === 'object' && payload.detail.code) {
        errorCode = payload.detail.code
      }
    } catch {
      // Ignore malformed error body and fall back to status mapping.
    }

    throw new ApiRequestError(
      response.status,
      errorCode,
      getFrenchErrorMessage(errorCode, response.status),
    )
  }

  return (await response.json()) as T
}
