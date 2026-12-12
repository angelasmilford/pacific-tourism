import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import { fetchDestination, type Destination } from "../api";

import DestinationMap from "../components/DestinationMap";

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

        {destination.latitude !== null &&
          destination.longitude !== null && (
            <DestinationMap
              name={destination.name}
              latitude={destination.latitude}
              longitude={destination.longitude}
            />
          )}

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

      <section>
        <h2>Attractions</h2>
        {destination.attractions.map((item) => (
          <article key={item.id}>
            <h3>{item.name}</h3>
            <p>{item.description}</p>
          </article>
        ))}
      </section>

      <section>
        <h2>Accommodations</h2>
        {destination.accommodations.map((item) => (
          <article key={item.id}>
            <h3>{item.name}</h3>
            <p>{item.accommodation_type}</p>
            <p>{item.description}</p>
          </article>
        ))}
      </section>

      <section>
        <h2>Restaurants</h2>
        {destination.restaurants.map((item) => (
          <article key={item.id}>
            <h3>{item.name}</h3>
            <p>{item.cuisine} · {item.price_range}</p>
            <p>{item.description}</p>
          </article>
        ))}
      </section>

      <section>
        <h2>Activities</h2>
        {destination.activities.map((item) => (
          <article key={item.id}>
            <h3>{item.name}</h3>
            <p>{item.category}</p>
            <p>{item.duration_minutes} minutes</p>
            <p>{item.description}</p>
          </article>
        ))}
      </section>
    </main>
  );
}