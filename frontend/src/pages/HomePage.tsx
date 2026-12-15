import { useEffect, useState } from "react";
import { Link } from "react-router";

import {
  fetchDashboardStatistics,
  fetchDestinations,
  type DashboardMetric,
  type DashboardStatistics,
  type Destination,
} from "../api";
import { getDestinationImage } from "../imageAssets";



function metricLabel(metric: string): string {
  return metric
    .replaceAll("_", " ")
    .replace(/^./, (letter) => letter.toUpperCase());
}

function formatMetricValue(metric: DashboardMetric): string {
  return new Intl.NumberFormat("en-US", {
    maximumFractionDigits: 0,
  }).format(metric.value);
}

export default function HomePage() {
  const [destinations, setDestinations] = useState<Destination[]>([]);
  const [error, setError] = useState("");
  const [searchInput, setSearchInput] = useState("");
  const [search, setSearch] = useState("");
  const [statistics, setStatistics] =
    useState<DashboardStatistics | null>(null);
  const [statisticsError, setStatisticsError] = useState("");

  useEffect(() => {
    fetchDestinations(search)
      .then(setDestinations)
      .catch((requestError: Error) => setError(requestError.message));
  }, [search]);

  useEffect(() => {
    fetchDashboardStatistics()
      .then(setStatistics)
      .catch((requestError: Error) =>
        setStatisticsError(requestError.message),
      );
  }, []);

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

      {statisticsError && (
        <p className="error">{statisticsError}</p>
      )}

      {statistics && (
        <section className="content-section statistics-section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">Know before you go</p>
              <h2>Tourism snapshot</h2>
            </div>
            <span className="result-count">
              Latest available figures
            </span>
          </div>

          <div className="statistics-grid">
            {statistics.countries.map((country) => (
              <article
                className="statistics-card"
                key={country.iso_code}
              >
                <div className="statistics-card-heading">
                  <div>
                    <p className="card-country">Tourism data</p>
                    <h3>{country.name}</h3>
                  </div>
                  <span className="statistics-year">
                    {country.year}
                  </span>
                </div>

                <div className="metric-list">
                  {country.metrics.map((metric) => (
                    <div className="metric-row" key={metric.metric}>
                      <span>{metricLabel(metric.metric)}</span>
                      <strong>
                        {formatMetricValue(metric)}
                      </strong>
                      <small>{metric.unit}</small>

                      {metric.source.url && (
                        <a
                          href={metric.source.url}
                          target="_blank"
                          rel="noreferrer"
                        >
                          Source ↗
                        </a>
                      )}
                    </div>
                  ))}
                </div>
              </article>
            ))}
          </div>
        </section>
      )}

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