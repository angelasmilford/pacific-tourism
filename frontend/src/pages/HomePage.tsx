import { useEffect, useState } from "react";
import { Link } from "react-router";

import { fetchDestinations, type Destination } from "../api";
import { getDestinationImage } from "../imageAssets";

export default function HomePage() {
  const [destinations, setDestinations] = useState<Destination[]>([]);
  const [error, setError] = useState("");
  const [searchInput, setSearchInput] = useState("");
  const [search, setSearch] = useState("");

  useEffect(() => {
    fetchDestinations(search)
      .then(setDestinations)
      .catch((requestError: Error) => setError(requestError.message));
  }, [search]);

  return (
    <main className="page-shell">
      <header className="hero home-hero">
        <div>
          <p className="eyebrow">Pacific Compass</p>
          <h1>Explore the Pacific</h1>
          <p>
            Discover destinations across Fiji, Samoa, and American Samoa.
          </p>
        </div>
      </header>

      <section className="content-section">
        <div className="section-heading">
          <div>
            <p className="eyebrow">Plan your escape</p>
            <h2>Featured destinations</h2>
          </div>
          <span className="result-count">
            {destinations.length} destinations
          </span>
        </div>

        {error && <p className="error">{error}</p>}

        <form
          className="search-form"
          onSubmit={(event) => {
            event.preventDefault();
            setSearch(searchInput);
          }}
        >
          <label htmlFor="destination-search">
            Search destinations
          </label>

          <input
            id="destination-search"
            value={searchInput}
            onChange={(event) => setSearchInput(event.target.value)}
            placeholder="Search destinations across the Pacific"
          />

          <button type="submit">Search</button>

          {search && (
            <button
              type="button"
              onClick={() => {
                setSearchInput("");
                setSearch("");
              }}
            >
              Clear
            </button>
          )}
        </form>

        <div className="destination-grid">
          {destinations.map((destination) => (
            <article className="destination-card" key={destination.id}>
              <Link
                className="destination-card-image"
                to={`/destinations/${destination.id}`}
              >
                <img
                  src={getDestinationImage(destination.slug)}
                  alt={`${destination.name}, ${destination.country}`}
                />

                {destination.is_featured && (
                  <span className="badge">Featured</span>
                )}
              </Link>

              <div className="destination-card-body">
                <p className="card-country">{destination.country}</p>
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