import { useState, type FormEvent } from "react";

import {
  searchAssistant,
  type AssistantResult,
} from "../api";

export default function AssistantPage() {
  const [question, setQuestion] = useState("");
  const [results, setResults] = useState<AssistantResult[]>([]);
  const [error, setError] = useState("");
  const [searched, setSearched] = useState(false);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();

    if (!question.trim()) {
      return;
    }

    setError("");
    setSearched(true);

    try {
      setResults(await searchAssistant(question));
    } catch (requestError) {
      setError((requestError as Error).message);
      setResults([]);
    }
  }

  return (
    <main>
      <header className="hero">
        <p className="eyebrow">Source assistant</p>
        <h1>Ask about the Pacific</h1>
        <p>
          Search verified tourism records and review their sources.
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

        <button type="submit">Search sources</button>
      </form>

      {error && <p className="error">{error}</p>}

      {searched && !error && results.length === 0 && (
        <p>No matching sources were found.</p>
      )}

      <section className="assistant-results">
        {results.map((result) => (
          <article className="source-card" key={result.title}>
            <p className="eyebrow">
              {result.destination || result.country}
            </p>

            <h2>{result.title}</h2>
            <p>{result.content}</p>

            <a
              href={result.source.url}
              target="_blank"
              rel="noreferrer"
            >
              View source: {result.source.publisher}
            </a>
          </article>
        ))}
      </section>
    </main>
  );
}