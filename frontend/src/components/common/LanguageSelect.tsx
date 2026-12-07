export interface SelectOption {
  value: string
  label: string
}

interface LanguageSelectProps {
  id: string
  label: string
  value: string
  options: readonly SelectOption[]
  disabled?: boolean
  onChange: (value: string) => void
}

export function LanguageSelect({
  id,
  label,
  value,
  options,
  disabled = false,
  onChange,
}: LanguageSelectProps) {
  return (
    <div className="field-group">
      <label className="field-label" htmlFor={id}>
        {label}
      </label>
      <select
        id={id}
        className="field-select"
        value={value}
        disabled={disabled || options.length === 0}
        onChange={(event) => onChange(event.target.value)}
      >
        {options.length === 0 ? (
          <option value="">Aucune langue disponible</option>
        ) : (
          options.map((option) => (
            <option key={option.value} value={option.value}>
              {option.label}
            </option>
          ))
        )}
      </select>
    </div>
  )
}
