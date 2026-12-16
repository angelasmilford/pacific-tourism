import { useEffect, useState } from "react";
import { Link } from "react-router";

import {
  fetchSavedTrip,
  removeSavedTripItem,
  type SavedTrip,
} from "../api";
import { useAuth } from "../AuthContext";

export default function TripPage() {
  const { token } = useAuth();
  const [trip, setTrip] = useState<SavedTrip | null>(null);
  const [error, setError] = useState("");
  const [removingId, setRemovingId] = useState<number | null>(null);

  useEffect(() => {
    if (!token) {
      return;
    }

    let cancelled = false;

    fetchSavedTrip(token)
      .then((nextTrip) => {
        if (!cancelled) {
          setTrip(nextTrip);
        }
      })
      .catch((requestError: Error) => {
        if (!cancelled) {
          setError(requestError.message);
        }
      });

    return () => {
      cancelled = true;
    };
  }, [token]);

  async function handleRemove(savedItemId: number) {
    if (!token) {
      return;
    }

    setRemovingId(savedItemId);
    setError("");

    try {
      await removeSavedTripItem(token, savedItemId);

      setTrip((currentTrip) =>
        currentTrip
          ? {
              ...currentTrip,
              items: currentTrip.items.filter(
                (item) => item.id !== savedItemId,
              ),
            }
          : currentTrip,
      );
    } catch (requestError) {
      setError(
        requestError instanceof Error
          ? requestError.message
          : "Could not remove item.",
      );
    } finally {
      setRemovingId(null);
    }
  }

  if (!token) {
    return (
      <main className="page-shell">
        <h1>My trip</h1>
        <p>Log in to view your saved trip.</p>
        <Link className="primary-button" to="/login">
          Log in
        </Link>
      </main>
    );
  }

  if (error && !trip) {
    return (
      <main className="page-shell">
        <p className="error">{error}</p>
      </main>
    );
  }

  if (!trip) {
    return (
      <main className="page-shell">
        <p>Loading your trip...</p>
      </main>
    );
  }

  return (
    <main className="page-shell trip-page">
      <Link className="back-link" to="/">
        ← Back to destinations
      </Link>

      <p className="eyebrow">Your itinerary</p>
      <h1>{trip.name}</h1>
      <p className="trip-summary">
        {trip.items.length} saved item
        {trip.items.length === 1 ? "" : "s"}
      </p>

      {error && <p className="error">{error}</p>}

      {trip.items.length === 0 ? (
        <section className="empty-trip">
          <h2>Your trip is empty</h2>
          <p>Save attractions, accommodations, restaurants, and activities to see them here.</p>
          <Link className="primary-button" to="/">
            Explore destinations
          </Link>
        </section>
      ) : (
        <section className="trip-list">
          {trip.items.map((item) => (
            <article className="trip-item" key={item.id}>
              <div>
                <p className="listing-card-meta">{item.kind}</p>
                <h2>{item.name}</h2>
                <p>{item.description}</p>

                {item.location && <p>{item.location}</p>}

                {item.website_url && (
                  <a
                    className="website-link"
                    href={item.website_url}
                    target="_blank"
                    rel="noreferrer"
                  >
                    View official source →
                  </a>
                )}
              </div>

              <button
                className="remove-trip-button"
                type="button"
                onClick={() => void handleRemove(item.id)}
                disabled={removingId === item.id}
              >
                {removingId === item.id ? "Removing..." : "Remove"}
              </button>
            </article>
          ))}
        </section>
      )}
    </main>
  );
}