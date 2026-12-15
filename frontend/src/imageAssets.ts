const destinationImages: Record<string, string> = {
  nadi: "/images/destinations/nadi.webp",
  suva: "/images/destinations/suva.webp",
  apia: "/images/destinations/apia.webp",
  salelologa: "/images/destinations/salelologa.webp",
  "pago-pago": "/images/destinations/pago-pago.webp",
};

const listingImages: Record<string, string> = {
  attraction: "/images/listings/attraction.webp",
  accommodation: "/images/listings/accommodation.webp",
  restaurant: "/images/listings/restaurant.webp",
  activity: "/images/listings/activity.webp",
};

export type ListingImageType = keyof typeof listingImages;

export function getDestinationImage(slug: string): string {
  return destinationImages[slug] ?? destinationImages.nadi;
}

export function getListingImage(type: ListingImageType): string {
  return listingImages[type];
}