import { useEffect, useState } from "react";
import { Link } from "react-router";

import { fetchDestinations, type Destination } from "../api";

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
    <main>
      <header className="hero">
        <p className="eyebrow">Pacific Compass</p>
        <h1>Explore the Pacific</h1>
        <p>Discover destinations across Fiji, Samoa, and American Samoa.</p>
      </header>

      <section>
        <h2>Destinations</h2>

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
              {destination.is_featured && (
                <span className="badge">Featured</span>
              )}

              <h3>{destination.name}</h3>
              <p>{destination.country}</p>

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