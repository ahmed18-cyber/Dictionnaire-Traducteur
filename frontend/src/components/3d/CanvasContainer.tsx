import { Component, lazy, type ReactNode, Suspense, useEffect, useState } from 'react'
import type { SupportedLanguageCode } from '../../types/dictionary'

const LazyScene = lazy(() => import('./Scene'))

interface ErrorBoundaryState {
  hasError: boolean
}

class CanvasErrorBoundary extends Component<
  { fallback: ReactNode; children: ReactNode },
  ErrorBoundaryState
> {
  state: ErrorBoundaryState = { hasError: false }

  static getDerivedStateFromError(): ErrorBoundaryState {
    return { hasError: true }
  }

  render() {
    if (this.state.hasError) {
      return this.props.fallback
    }
    return this.props.children
  }
}

function supportsWebGL(): boolean {
  try {
    const canvas = document.createElement('canvas')
    return Boolean(
      canvas.getContext('webgl2') || canvas.getContext('webgl'),
    )
  } catch {
    return false
  }
}

interface CanvasContainerProps {
  activeLanguage: SupportedLanguageCode
}

export function CanvasContainer({ activeLanguage }: CanvasContainerProps) {
  const [webGlReady] = useState(() => supportsWebGL())
  const [reducedMotion, setReducedMotion] = useState(() =>
    window.matchMedia('(prefers-reduced-motion: reduce)').matches,
  )

  useEffect(() => {
    const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)')
    const onChange = (event: MediaQueryListEvent) => {
      setReducedMotion(event.matches)
    }
    mediaQuery.addEventListener('change', onChange)
    return () => mediaQuery.removeEventListener('change', onChange)
  }, [])

  const fallback = (
    <div className="astrolabe-fallback">
      <div className="astrolabe-fallback__ring" aria-hidden="true">
        {activeLanguage.toUpperCase()}
      </div>
      <p>Astrolabe linguistique — FR • EN • AR • ES</p>
    </div>
  )

  return (
    <div className="language-orb-container" aria-hidden="true">
      {webGlReady ? (
        <CanvasErrorBoundary fallback={fallback}>
          <Suspense fallback={fallback}>
            <LazyScene
              activeLanguage={activeLanguage}
              reducedMotion={reducedMotion}
            />
          </Suspense>
        </CanvasErrorBoundary>
      ) : (
        fallback
      )}
    </div>
  )
}
