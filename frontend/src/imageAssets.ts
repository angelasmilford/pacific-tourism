const destinationImages: Record<string, string> = {
  nadi: "/images/destinations/nadi.webp",
  suva: "/images/destinations/suva.webp",
  apia: "/images/destinations/apia.webp",
  salelologa: "/images/destinations/salelologa.webp",
  "pago-pago": "/images/destinations/pago-pago.webp",
};

export type ListingImageType =
  | "attraction"
  | "accommodation"
  | "restaurant"
  | "activity";

const listingFolders: Record<ListingImageType, string> = {
  attraction: "attractions",
  accommodation: "accommodations",
  restaurant: "restaurants",
  activity: "activities",
};

const listingFallbackImages: Record<ListingImageType, string> = {
  attraction: "/images/listings/attraction.webp",
  accommodation: "/images/listings/accommodation.webp",
  restaurant: "/images/listings/restaurant.webp",
  activity: "/images/listings/activity.webp",
};

export function getDestinationImage(slug: string): string {
  return destinationImages[slug] ?? destinationImages.nadi;
}

export function getListingImage(
  type: ListingImageType,
  slug: string,
): string {
  return `/images/listings/${listingFolders[type]}/${slug}.webp`;
}

export function getListingFallbackImage(
  type: ListingImageType,
): string {
  return listingFallbackImages[type];
}