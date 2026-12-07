import { useFrame } from '@react-three/fiber'
import { useMemo, useRef } from 'react'
import * as THREE from 'three'
import type { SupportedLanguageCode } from '../../types/dictionary'

interface RingConfig {
  code: SupportedLanguageCode
  radius: number
  tube: number
  tilt: [number, number, number]
  speed: number
  nodeAngleOffset: number
}

const RING_CONFIGS: readonly RingConfig[] = [
  {
    code: 'fr',
    radius: 1.42,
    tube: 0.022,
    tilt: [0.42, 0.2, 0.15],
    speed: 0.24,
    nodeAngleOffset: 0.5,
  },
  {
    code: 'en',
    radius: 1.72,
    tube: 0.018,
    tilt: [-0.55, 0.35, -0.25],
    speed: -0.19,
    nodeAngleOffset: 2.1,
  },
  {
    code: 'ar',
    radius: 2.02,
    tube: 0.02,
    tilt: [0.85, -0.4, 0.35],
    speed: 0.15,
    nodeAngleOffset: 3.7,
  },
  {
    code: 'es',
    radius: 2.3,
    tube: 0.016,
    tilt: [-0.25, -0.65, 0.5],
    speed: -0.12,
    nodeAngleOffset: 5.0,
  },
]

interface LinguaSculptureProps {
  activeLanguage: SupportedLanguageCode
  reducedMotion: boolean
}

export function LinguaSculpture({
  activeLanguage,
  reducedMotion,
}: LinguaSculptureProps) {
  const rootRef = useRef<THREE.Group>(null)
  const coreRef = useRef<THREE.Mesh>(null)
  const cageRef = useRef<THREE.Mesh>(null)
  const ringRefs = useRef<Array<THREE.Group | null>>([])

  const coreGeometry = useMemo(() => new THREE.IcosahedronGeometry(0.76, 1), [])
  const cageGeometry = useMemo(() => new THREE.IcosahedronGeometry(0.95, 0), [])

  useFrame((state, delta) => {
    const dt = Math.min(delta, 0.05)

    if (rootRef.current) {
      const targetX = reducedMotion ? 0 : -state.pointer.y * 0.22
      const targetY = reducedMotion ? 0 : state.pointer.x * 0.28
      rootRef.current.rotation.x = THREE.MathUtils.lerp(
        rootRef.current.rotation.x,
        targetX,
        dt * 3.5,
      )
      rootRef.current.rotation.y = THREE.MathUtils.lerp(
        rootRef.current.rotation.y,
        targetY,
        dt * 3.5,
      )
    }

    if (!reducedMotion) {
      const elapsed = state.clock.elapsedTime
      if (coreRef.current) {
        coreRef.current.rotation.y = elapsed * 0.18
        coreRef.current.rotation.z = Math.sin(elapsed * 0.35) * 0.08
        coreRef.current.position.y = Math.sin(elapsed * 0.9) * 0.05
      }
      if (cageRef.current) {
        cageRef.current.rotation.y = -elapsed * 0.11
        cageRef.current.rotation.x = elapsed * 0.07
        cageRef.current.position.y = Math.sin(elapsed * 0.9) * 0.05
      }
    }

    RING_CONFIGS.forEach((ring, idx) => {
      const group = ringRefs.current[idx]
      if (!group) {
        return
      }
      const isActive = ring.code === activeLanguage
      const targetScale = isActive ? 1.045 : 1.0
      group.scale.setScalar(
        THREE.MathUtils.lerp(group.scale.x, targetScale, dt * 5),
      )

      if (!reducedMotion) {
        const multiplier = isActive ? 1.65 : 1.0
        group.rotation.z += ring.speed * multiplier * dt
      }
    })
  })

  return (
    <group ref={rootRef}>
      {/* Faceted porcelain core */}
      <mesh ref={coreRef} geometry={coreGeometry}>
        <meshPhysicalMaterial
          color="#faf9f6"
          roughness={0.22}
          metalness={0.05}
          clearcoat={0.6}
          clearcoatRoughness={0.2}
        />
      </mesh>

      {/* Architectural wireframe polyhedron cage */}
      <mesh ref={cageRef} geometry={cageGeometry}>
        <meshStandardMaterial
          color="#5b6152"
          wireframe
          transparent
          opacity={0.42}
        />
      </mesh>

      {/* Concentric language gimbal rings */}
      {RING_CONFIGS.map((ring, idx) => {
        const isActive = ring.code === activeLanguage
        const nodeX = Math.cos(ring.nodeAngleOffset) * ring.radius
        const nodeY = Math.sin(ring.nodeAngleOffset) * ring.radius

        return (
          <group key={ring.code} rotation={ring.tilt}>
            <group
              ref={(el) => {
                ringRefs.current[idx] = el
              }}
            >
              <mesh>
                <torusGeometry args={[ring.radius, ring.tube, 20, 96]} />
                <meshStandardMaterial
                  color={isActive ? '#5b6152' : '#c8c6bd'}
                  roughness={isActive ? 0.25 : 0.45}
                  metalness={isActive ? 0.35 : 0.15}
                />
              </mesh>
              <mesh position={[nodeX, nodeY, 0]}>
                <sphereGeometry args={[isActive ? 0.082 : 0.055, 20, 20]} />
                <meshStandardMaterial
                  color={isActive ? '#20211e' : '#7b7f73'}
                  roughness={0.25}
                  metalness={0.3}
                />
              </mesh>
            </group>
          </group>
        )
      })}
    </group>
  )
}
