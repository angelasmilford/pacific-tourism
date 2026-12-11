import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import { fetchCountry, type Country } from "../api";

export default function CountryPage() {
  const { slug } = useParams<{ slug: string }>();
  const [country, setCountry] = useState<Country | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!slug) {
      setError("Country slug is missing.");
      return;
    }

    fetchCountry(slug)
      .then(setCountry)
      .catch((requestError: Error) => setError(requestError.message));
  }, [slug]);

  if (error) {
    return <main><p className="error">{error}</p></main>;
  }

  if (!country) {
    return <main><p>Loading country...</p></main>;
  }

  return (
    <main>
      <Link to="/">← Back home</Link>

      <header className="hero">
        <p className="eyebrow">Pacific Compass</p>
        <h1>{country.name}</h1>
        <p>{country.description || "Explore destinations in Fiji."}</p>
      </header>

      <section>
        <h2>Destinations in {country.name}</h2>

        <div className="destination-grid">
          {country.destinations.map((destination) => (
            <article className="destination-card" key={destination.id}>
              <h3>{destination.name}</h3>

              {destination.location && (
                <p className="location">{destination.location}</p>
              )}

              <Link to={`/destinations/${destination.id}`}>
                View destination
              </Link>
            </article>
          ))}
        </div>
      </section>
    </main>
  );
}