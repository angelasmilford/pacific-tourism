import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import { fetchCountry, type Country } from "../api";
import { getDestinationImage } from "../imageAssets";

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
    return (
      <main className="page-shell">
        <p className="error">{error}</p>
      </main>
    );
  }

  if (!country) {
    return (
      <main className="page-shell">
        <p>Loading country...</p>
      </main>
    );
  }

  const heroDestination = country.destinations[0];

  return (
    <main className="page-shell country-page">
      <Link className="back-link" to="/">
        ← Back home
      </Link>

      <header className="country-hero">
        <div className="country-hero-copy">
          <p className="eyebrow">Pacific destination guide</p>
          <h1>{country.name}</h1>
          <p>
            {country.description ||
              `Explore destinations across ${country.name}.`}
          </p>
        </div>

        <img
          className="country-hero-image"
          src={getDestinationImage(heroDestination?.slug ?? "nadi")}
          alt={`${country.name} destination`}
        />
      </header>

      <section className="content-section">
        <div className="section-heading">
          <div>
            <p className="eyebrow">Plan your journey</p>
            <h2>Destinations in {country.name}</h2>
          </div>

          <span className="result-count">
            {country.destinations.length} destinations
          </span>
        </div>

        <div className="destination-grid">
          {country.destinations.map((destination) => (
            <article className="destination-card" key={destination.id}>
              <Link
                className="destination-card-image"
                to={`/destinations/${destination.id}`}
              >
                <img
                  src={getDestinationImage(destination.slug)}
                  alt={`${destination.name}, ${country.name}`}
                />

                {destination.is_featured && (
                  <span className="badge">Featured</span>
                )}
              </Link>

              <div className="destination-card-body">
                <p className="card-country">{country.name}</p>
                <h3>{destination.name}</h3>

                {destination.location && (
                  <p className="location">{destination.location}</p>
                )}

                {destination.summary && (
                  <p>{destination.summary}</p>
                )}

                <Link
                  className="card-link"
                  to={`/destinations/${destination.id}`}
                >
                  Explore destination →
                </Link>
              </div>
            </article>
          ))}
        </div>
      </section>
    </main>
  );
}