import { useState, type FormEvent } from "react";

import {
  askAssistant,
  type AssistantAnswer,
} from "../api";

export default function AssistantPage() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState<AssistantAnswer | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();

    if (!question.trim()) {
      return;
    }

    setError("");
    setAnswer(null);
    setLoading(true);

    try {
      setAnswer(await askAssistant(question));
    } catch (requestError) {
      setError((requestError as Error).message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main>
      <header className="hero">
        <p className="eyebrow">Pacific Compass</p>
        <h1>Ask the assistant</h1>
        <p>
          Ask tourism questions and receive source-backed answers.
        </p>
      </header>

      <form className="assistant-form" onSubmit={handleSubmit}>
        <label htmlFor="assistant-question">
          What would you like to know?
        </label>

        <input
          id="assistant-question"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="What activities are available in Nadi?"
        />

        <button type="submit" disabled={loading}>
          {loading ? "Asking..." : "Ask assistant"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {answer && (
        <>
          <article className="assistant-answer">
            <h2>Answer</h2>
            <p>{answer.answer}</p>
          </article>

          <section className="source-list">
            <h2>Sources</h2>

            {answer.sources.map((source) => (
              <article className="source-card" key={source.source.url}>
                <h3>{source.title}</h3>

                <p>
                  {source.source.publisher}
                  {source.destination && ` · ${source.destination}`}
                </p>

                <a
                  href={source.source.url}
                  target="_blank"
                  rel="noreferrer"
                >
                  View source
                </a>
              </article>
            ))}
          </section>
        </>
      )}
    </main>
  );
}