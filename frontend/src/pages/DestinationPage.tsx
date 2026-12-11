import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import { fetchDestination, type Destination } from "../api";

export default function DestinationPage() {
  const { id } = useParams<{ id: string }>();
  const [destination, setDestination] = useState<Destination | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!id) {
      setError("Destination ID is missing.");
      return;
    }

    fetchDestination(id)
      .then(setDestination)
      .catch((requestError: Error) => setError(requestError.message));
  }, [id]);

  if (error) {
    return (
      <main>
        <p className="error">{error}</p>
        <Link to="/">Back to destinations</Link>
      </main>
    );
  }

  if (!destination) {
    return <main><p>Loading destination...</p></main>;
  }

  return (
    <main>
      <Link to="/">← Back to destinations</Link>

      <article className="detail-card">
        <p className="eyebrow">{destination.country}</p>
        <h1>{destination.name}</h1>

        {destination.location && (
          <p className="location">{destination.location}</p>
        )}

        {destination.summary && <p>{destination.summary}</p>}
        {destination.description && <p>{destination.description}</p>}

        {destination.website_url && (
          <a
            href={destination.website_url}
            target="_blank"
            rel="noreferrer"
          >
            Visit official website
          </a>
        )}
      </article>
    </main>
  );
}