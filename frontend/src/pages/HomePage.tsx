import { useEffect, useState } from "react";
import { Link } from "react-router";

import { fetchDestinations, type Destination } from "../api";

export default function HomePage() {
  const [destinations, setDestinations] = useState<Destination[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchDestinations()
      .then(setDestinations)
      .catch((requestError: Error) => setError(requestError.message));
  }, []);

  return (
    <main>
      <header className="hero">
        <p className="eyebrow">Pacific Compass</p>
        <h1>Explore Fiji</h1>
        <p>Discover destinations across the Pacific Islands.</p>
      </header>

      <section>
        <h2>Fiji destinations</h2>

        {error && <p className="error">{error}</p>}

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