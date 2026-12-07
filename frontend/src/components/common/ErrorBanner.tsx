interface ErrorBannerProps {
  title?: string
  message: string
  onRetry?: () => void
  retryLabel?: string
}

export function ErrorBanner({
  title = 'Une erreur est survenue',
  message,
  onRetry,
  retryLabel = 'Réessayer',
}: ErrorBannerProps) {
  return (
    <div className="error-banner" role="alert">
      <div className="error-banner__content">
        <p className="error-banner__title">{title}</p>
        <p className="error-banner__message">{message}</p>
      </div>
      {onRetry ? (
        <button
          type="button"
          className="btn btn--secondary btn--sm"
          onClick={onRetry}
        >
          {retryLabel}
        </button>
      ) : null}
    </div>
  )
}
