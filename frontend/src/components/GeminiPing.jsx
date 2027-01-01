import { useState } from 'react'
import { pingGemini } from '../api/gemini.js'

export default function GeminiPing() {
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  async function handleClick() {
    setLoading(true)
    setResult(null)
    setError(null)
    try {
      setResult(await pingGemini())
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <section>
      <button type="button" onClick={handleClick} disabled={loading}>
        {loading ? 'Pinging…' : 'Ping Gemini'}
      </button>
      <div aria-live="polite">
        {result && (
          <p>
            <strong>{result.model}:</strong> {result.message}
          </p>
        )}
        {error && <p className="error">{error}</p>}
      </div>
    </section>
  )
}
