import { Canvas } from '@react-three/fiber'
import type { SupportedLanguageCode } from '../../types/dictionary'
import { StudioEnvironment } from './Environment'
import { LinguaSculpture } from './LinguaSculpture'

interface SceneProps {
  activeLanguage: SupportedLanguageCode
  reducedMotion: boolean
}

export default function Scene({ activeLanguage, reducedMotion }: SceneProps) {
  return (
    <Canvas
      className="language-orb-canvas"
      dpr={[1, 2]}
      camera={{ position: [0, 0, 6.2], fov: 42 }}
      gl={{ antialias: true, alpha: true, powerPreference: 'high-performance' }}
    >
      <StudioEnvironment />
      <LinguaSculpture
        activeLanguage={activeLanguage}
        reducedMotion={reducedMotion}
      />
    </Canvas>
  )
}
