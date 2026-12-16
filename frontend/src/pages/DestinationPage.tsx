import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import {
  fetchDestination,
  saveTripItem,
  type Destination,
  type TourismItem,
} from "../api";
import {
  getDestinationImage,
  getListingFallbackImage,
  getListingImage,
  type ListingImageType,
} from "../imageAssets";
import DestinationMap from "../components/DestinationMap";

import { useAuth } from "../AuthContext";

type ListingCardProps = {
  item: TourismItem;
  imageType: ListingImageType;
  meta?: string;
};

function ListingCard({
  item,
  imageType,
  meta,
}: ListingCardProps) {
  const { user, token } = useAuth();
  const [isSaving, setIsSaving] = useState(false);
  const [isSaved, setIsSaved] = useState(false);
  const [saveError, setSaveError] = useState("");

  async function handleSave() {
    if (!token) {
      return;
    }

    setIsSaving(true);
    setSaveError("");

    try {
      await saveTripItem(token, imageType, item.id);
      setIsSaved(true);
    } catch (requestError) {
      setSaveError(
        requestError instanceof Error
          ? requestError.message
          : "Could not save item.",
      );
    } finally {
      setIsSaving(false);
    }
  }

  return (
    <article className="listing-card">
      <div className="listing-card-image">
        <img
          src={getListingImage(imageType, item.slug)}
          alt={item.name}
          onError={(event) => {
            event.currentTarget.onerror = null;
            event.currentTarget.src =
              getListingFallbackImage(imageType);
          }}
        />
      </div>

      <div className="listing-card-body">
        {meta && <p className="listing-card-meta">{meta}</p>}

        <h3>{item.name}</h3>
        <p>{item.description}</p>

        <div className="listing-card-actions">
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

          {user && token ? (
            <button
              className={`save-icon-button ${
                isSaved ? "is-saved" : ""
              }`}
              type="button"
              onClick={() => void handleSave()}
              disabled={isSaving || isSaved}
              aria-label={
                isSaved ? "Saved to trip" : "Save to trip"
              }
              title={isSaved ? "Saved to trip" : "Save to trip"}
            >
              {isSaving ? "…" : isSaved ? "♥" : "♡"}
            </button>
          ) : (
            <Link
              className="save-icon-button"
              to="/login"
              aria-label="Log in to save"
              title="Log in to save"
            >
              ♡
            </Link>
          )}
        </div>

        {saveError && <p className="error">{saveError}</p>}
      </div>
    </article>
  );
}

function EmptySection({ title }: { title: string }) {
  return (
    <section className="listing-section">
      <div className="section-heading">
        <h2>{title}</h2>
      </div>
      <p className="empty-state">
        No records are available for this category yet.
      </p>
    </section>
  );
}

export default function DestinationPage() {
  const { id } = useParams<{ id: string }>();
  const [destination, setDestination] =
    useState<Destination | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!id) {
      return;
    }

    let cancelled = false;

    fetchDestination(id)
      .then((nextDestination) => {
        if (!cancelled) {
          setDestination(nextDestination);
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
  }, [id]);

  if (error) {
    return (
      <main className="page-shell">
        <p className="error">{error}</p>
        <Link to="/">Back to destinations</Link>
      </main>
    );
  }

  if (!id) {
    return (
      <main className="page-shell">
        <p className="error">Destination ID is missing.</p>
        <Link to="/">Back to destinations</Link>
      </main>
    );
  }

  if (!destination) {
    return (
      <main className="page-shell">
        <p>Loading destination...</p>
      </main>
    );
  }

  const hasMap =
    destination.latitude !== null &&
    destination.longitude !== null;

  return (
    <main className="page-shell destination-page">
      <Link className="back-link" to="/">
        ← Back to destinations
      </Link>

      <section className="destination-hero">
        <div className="destination-hero-copy">
          <p className="eyebrow">{destination.country}</p>
          <h1>{destination.name}</h1>

          {destination.location && (
            <p className="destination-location">
              {destination.location}
            </p>
          )}

          <p className="destination-summary">
            {destination.summary}
          </p>

          {destination.website_url && (
            <a
              className="primary-button"
              href={destination.website_url}
              target="_blank"
              rel="noreferrer"
            >
              Visit official website ↗
            </a>
          )}
        </div>

        <img
          className="destination-hero-image"
          src={getDestinationImage(destination.slug)}
          alt={`${destination.name}, ${destination.country}`}
        />
      </section>

      <section className="destination-overview-grid">
        <article className="overview-panel">
          <p className="eyebrow">About the destination</p>
          <h2>Make your visit memorable</h2>

          {destination.description && (
            <p>{destination.description}</p>
          )}

          <div className="overview-stats">
            <div>
              <strong>{destination.attractions.length}</strong>
              <span>Attractions</span>
            </div>
            <div>
              <strong>{destination.accommodations.length}</strong>
              <span>Places to stay</span>
            </div>
            <div>
              <strong>{destination.restaurants.length}</strong>
              <span>Restaurants</span>
            </div>
            <div>
              <strong>{destination.activities.length}</strong>
              <span>Activities</span>
            </div>
          </div>
        </article>

        {hasMap && (
          <aside className="map-panel">
            <p className="eyebrow">Find your way</p>
            <h2>{destination.name} map</h2>

            <DestinationMap
              name={destination.name}
              latitude={destination.latitude!}
              longitude={destination.longitude!}
            />
          </aside>
        )}
      </section>

      {destination.attractions.length > 0 ? (
        <section className="listing-section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">See and do</p>
              <h2>Attractions</h2>
            </div>
          </div>

          <div className="listing-grid">
            {destination.attractions.map((item) => (
              <ListingCard
                key={item.id}
                item={item}
                imageType="attraction"
              />
            ))}
          </div>
        </section>
      ) : (
        <EmptySection title="Attractions" />
      )}

      {destination.accommodations.length > 0 ? (
        <section className="listing-section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">Rest well</p>
              <h2>Accommodations</h2>
            </div>
          </div>

          <div className="listing-grid">
            {destination.accommodations.map((item) => (
              <ListingCard
                key={item.id}
                item={item}
                imageType="accommodation"
                meta={item.accommodation_type}
              />
            ))}
          </div>
        </section>
      ) : (
        <EmptySection title="Accommodations" />
      )}

      {destination.restaurants.length > 0 ? (
        <section className="listing-section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">Taste the islands</p>
              <h2>Restaurants</h2>
            </div>
          </div>

          <div className="listing-grid">
            {destination.restaurants.map((item) => (
              <ListingCard
                key={item.id}
                item={item}
                imageType="restaurant"
                meta={`${item.cuisine} · ${item.price_range}`}
              />
            ))}
          </div>
        </section>
      ) : (
        <EmptySection title="Restaurants" />
      )}

      {destination.activities.length > 0 ? (
        <section className="listing-section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">Make memories</p>
              <h2>Activities</h2>
            </div>
          </div>

          <div className="listing-grid">
            {destination.activities.map((item) => (
              <ListingCard
                key={item.id}
                item={item}
                imageType="activity"
                meta={
                  item.duration_minutes
                    ? `${item.category} · ${item.duration_minutes} minutes`
                    : item.category
                }
              />
            ))}
          </div>
        </section>
      ) : (
        <EmptySection title="Activities" />
      )}
    </main>
  );
}