import { useEffect, useState } from "react";
import { Link } from "react-router";

import {
  fetchSavedTrip,
  removeSavedTripItem,
  type SavedTrip,
} from "../api";
import { useAuth } from "../AuthContext";

export default function TripPage() {
  const { token, user, isLoading: authLoading } = useAuth();
  const [trip, setTrip] = useState<SavedTrip | null>(null);
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    if (!token) {
      setIsLoading(false);
      return;
    }

    let cancelled = false;

    fetchSavedTrip(token)
      .then((savedTrip) => {
        if (!cancelled) {
          setTrip(savedTrip);
        }
      })
      .catch((requestError) => {
        if (!cancelled) {
          setError(
            requestError instanceof Error
              ? requestError.message
              : "Could not load your trip.",
          );
        }
      })
      .finally(() => {
        if (!cancelled) {
          setIsLoading(false);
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
    }
  }

  if (authLoading || isLoading) {
    return (
      <main className="page-shell">
        <p>Loading your trip...</p>
      </main>
    );
  }

  if (!user || !token) {
    return (
      <main className="page-shell auth-page">
        <section className="form-card">
          <p className="eyebrow">Personal trip</p>
          <h1>Log in to view your trip</h1>
          <Link className="primary-button" to="/login">
            Log in
          </Link>
        </section>
      </main>
    );
  }

  return (
    <main className="page-shell trip-page">
      <div className="section-heading">
        <div>
          <p className="eyebrow">Your Pacific journey</p>
          <h1>{trip?.name ?? "My Pacific Trip"}</h1>
        </div>
        <span className="result-count">
          {trip?.items.length ?? 0} saved items
        </span>
      </div>

      {error && <p className="error">{error}</p>}

      {!trip?.items.length ? (
        <section className="empty-state-panel">
          <h2>Your trip is empty</h2>
          <p>
            Save an attraction from a destination page to see it here.
          </p>
          <Link className="primary-button" to="/">
            Explore destinations
          </Link>
        </section>
      ) : (
        <div className="trip-list">
          {trip.items.map((item) => (
            <article className="trip-item" key={item.id}>
              <div>
                <p className="listing-card-meta">
                  {item.kind} · {item.destination}
                </p>
                <h2>{item.name}</h2>
                <p>{item.description}</p>

                {item.website_url && (
                  <a
                    className="website-link"
                    href={item.website_url}
                    target="_blank"
                    rel="noreferrer"
                  >
                    View official source ↗
                  </a>
                )}
              </div>

              <button
                className="secondary-button"
                type="button"
                onClick={() => void handleRemove(item.id)}
              >
                Remove
              </button>
            </article>
          ))}
        </div>
      )}
    </main>
  );
}