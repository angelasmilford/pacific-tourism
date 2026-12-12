export type TourismItem = {
  id: number;
  name: string;
  slug: string;
  location: string | null;
  description: string;
  website_url: string;
  is_featured: boolean;
  is_active: boolean;
};

export type Accommodation = TourismItem & {
  accommodation_type: string;
};

export type Restaurant = TourismItem & {
  cuisine: string;
  price_range: string;
};

export type Activity = TourismItem & {
  category: string;
  duration_minutes: number | null;
};

export type Destination = {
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
  attractions: TourismItem[];
  accommodations: Accommodation[];
  restaurants: Restaurant[];
  activities: Activity[];
  latitude: number | null;
  longitude: number | null;
};

export type CountryDestination = {
  id: number;
  name: string;
  slug: string;
  location: string | null;
  summary: string;
  description: string;
  website_url: string;
  is_featured: boolean;
  is_active: boolean;
};

function getItems(data: Destination[] | { results: Destination[] }) {
  return Array.isArray(data) ? data : data.results;
}

export async function fetchDestinations(
  search = "",
): Promise<Destination[]> {
  const query = search.trim()
    ? `?search=${encodeURIComponent(search.trim())}`
    : "";

  const response = await fetch(`/api/destinations/${query}`);

  if (!response.ok) {
    throw new Error(`Could not load destinations: ${response.status}`);
  }

  return getItems(await response.json());
}

export async function fetchDestination(id: string): Promise<Destination> {
  const response = await fetch(`/api/destinations/${id}/`);

  if (!response.ok) {
    throw new Error(`Could not load destination: ${response.status}`);
  }

  return response.json();
}

export type Country = {
  id: number;
  name: string;
  iso_code: string;
  slug: string;
  description: string;
  is_active: boolean;
  destinations: CountryDestination[];
};

export async function fetchCountry(slug: string): Promise<Country> {
  const response = await fetch(`/api/countries/${slug}/`);

  if (!response.ok) {
    throw new Error(`Could not load country: ${response.status}`);
  }

  return response.json();
}