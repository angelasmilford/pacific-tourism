const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL ?? ""
).replace(/\/$/, "");

function apiUrl(path: string) {
  return `${API_BASE_URL}${path}`;
}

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

  const response = await fetch(apiUrl(`/api/destinations/${query}`));

  if (!response.ok) {
    throw new Error(`Could not load destinations: ${response.status}`);
  }

  return getItems(await response.json());
}

export async function fetchDestination(id: string): Promise<Destination> {
  const response = await fetch(apiUrl(`/api/destinations/${id}/`));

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
  const response = await fetch(apiUrl(`/api/countries/${slug}/`));

  if (!response.ok) {
    throw new Error(`Could not load country: ${response.status}`);
  }

  return response.json();
}

export type DashboardMetric = {
  metric: string;
  value: number;
  unit: string;
  notes: string;
  source: {
    name: string;
    publisher: string;
    url: string;
  };
};

export type DashboardCountryStatistics = {
  name: string;
  iso_code: string;
  year: number;
  metrics: DashboardMetric[];
};

export type DashboardStatistics = {
  countries: DashboardCountryStatistics[];
};

export async function fetchDashboardStatistics(): Promise<DashboardStatistics> {
  const response = await fetch(apiUrl("/api/dashboard-statistics/"));

  if (!response.ok) {
    throw new Error(
      `Could not load dashboard statistics: ${response.status}`,
    );
  }

  return response.json();
}

export type AssistantResult = {
  title: string;
  content: string;
  distance: number;
  source: {
    title: string;
    publisher: string;
    url: string;
  };
  country: string | null;
  destination: string | null;
};

export async function searchAssistant(
  query: string,
  limit = 5,
): Promise<AssistantResult[]> {
  const params = new URLSearchParams({
    q: query,
    limit: String(limit),
  });

  const response = await fetch(apiUrl(`/api/assistant/search/?${params}`));

  if (!response.ok) {
    throw new Error(`Could not search sources: ${response.status}`);
  }

  const data: { results: AssistantResult[] } =
    await response.json();

  return data.results;
}

export type AssistantSource = {
  title: string;
  content: string;
  distance: number;
  source: {
    title: string;
    publisher: string;
    url: string;
  };
  country: string | null;
  destination: string | null;
};

export type AssistantAnswer = {
  question: string;
  answer: string;
  sources: AssistantSource[];
};

export async function askAssistant(
  question: string,
): Promise<AssistantAnswer> {
  const response = await fetch(apiUrl("/api/assistant/ask/"), {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ question }),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(
      data.detail || `Could not generate an answer: ${response.status}`,
    );
  }

  return data;
}