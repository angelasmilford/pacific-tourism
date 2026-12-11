import { useEffect, useState } from "react";
import "./App.css";

type Destination = {
  id: number;
  name: string;
  slug: string;
  country: string;
  location: string | null;
  summary: string;
  description: string;
  website_url: string;
  is_featured: boolean;
  is_active: boolean;
};

function App() {
  const [destinations, setDestinations] = useState<Destination[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadDestinations() {
      try {
        const response = await fetch("/api/destinations/");

        if (!response.ok) {
          throw new Error(`Request failed: ${response.status}`);
        }

        const data = await response.json();

        setDestinations(
          Array.isArray(data) ? data : data.results ?? [],
        );
      } catch (requestError) {
        setError(
          requestError instanceof Error
            ? requestError.message
            : "Could not load destinations.",
        );
      } finally {
        setLoading(false);
      }
    }

    loadDestinations();
  }, []);

  return (
    <main>
      <header className="hero">
        <p className="eyebrow">Pacific Compass</p>
        <h1>Explore Fiji</h1>
        <p>
          Discover destinations and experiences across the Pacific Islands.
        </p>
      </header>

      <section>
        <h2>Fiji destinations</h2>

        {loading && <p>Loading destinations...</p>}
        {error && <p className="error">{error}</p>}

        {!loading && !error && destinations.length === 0 && (
          <p>No destinations are currently available.</p>
        )}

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

              {destination.summary && <p>{destination.summary}</p>}
            </article>
          ))}
        </div>
      </section>
    </main>
  );
}

export default App;