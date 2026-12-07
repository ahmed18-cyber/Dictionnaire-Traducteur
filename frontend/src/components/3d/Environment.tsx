export function StudioEnvironment() {
  return (
    <>
      <hemisphereLight args={['#ffffff', '#d8d5cc', 1.1]} />
      <directionalLight position={[6, 8, 7]} intensity={1.6} color="#fffdf8" />
      <directionalLight position={[-6, -4, 4]} intensity={0.65} color="#dce2d5" />
      <pointLight position={[0, -5, -4]} intensity={0.45} color="#eae9e3" />
    </>
  )
}
