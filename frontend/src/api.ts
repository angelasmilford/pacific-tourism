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

export type AuthUser = {
  id: number;
  username: string;
  email: string;
  display_name: string;
  role: string;
};

export type AuthResponse = {
  token: string;
  user: AuthUser;
};

export type RegisterInput = {
  username: string;
  email: string;
  display_name: string;
  password: string;
  password_confirm: string;
};

async function apiErrorMessage(
  response: Response,
  fallback: string,
): Promise<string> {
  const data = (await response.json().catch(() => null)) as unknown;

  if (typeof data === "object" && data !== null) {
    const messages = Object.values(
      data as Record<string, unknown>,
    )
      .flatMap((value) =>
        Array.isArray(value) ? value : [value],
      )
      .filter(
        (value): value is string =>
          typeof value === "string",
      );

    if (messages.length > 0) {
      return messages.join(" ");
    }
  }

  return `${fallback}: ${response.status}`;
}

function authHeaders(token: string): HeadersInit {
  return {
    Authorization: `Token ${token}`,
  };
}

export async function registerUser(
  input: RegisterInput,
): Promise<AuthResponse> {
  const response = await fetch(apiUrl("/api/auth/register/"), {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(input),
  });

  if (!response.ok) {
    throw new Error(
      await apiErrorMessage(response, "Registration failed"),
    );
  }

  return response.json();
}

export async function loginUser(
  username: string,
  password: string,
): Promise<AuthResponse> {
  const response = await fetch(apiUrl("/api/auth/login/"), {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ username, password }),
  });

  if (!response.ok) {
    throw new Error(
      await apiErrorMessage(response, "Login failed"),
    );
  }

  return response.json();
}

export async function fetchCurrentUser(
  token: string,
): Promise<AuthUser> {
  const response = await fetch(apiUrl("/api/auth/me/"), {
    headers: authHeaders(token),
  });

  if (!response.ok) {
    throw new Error(
      await apiErrorMessage(response, "Could not load user"),
    );
  }

  return response.json();
}

export async function logoutUser(token: string): Promise<void> {
  const response = await fetch(apiUrl("/api/auth/logout/"), {
    method: "POST",
    headers: authHeaders(token),
  });

  if (!response.ok) {
    throw new Error(
      await apiErrorMessage(response, "Logout failed"),
    );
  }
}

export type SavedTripItem = {
  id: number;
  item_id: number;
  kind: string;
  name: string;
  slug: string;
  description: string;
  website_url: string;
  destination: string;
  location: string | null;
  position: number;
};

export type SavedTrip = {
  id: number;
  name: string;
  items: SavedTripItem[];
};

export async function fetchSavedTrip(
  token: string,
): Promise<SavedTrip> {
  const response = await fetch(apiUrl("/api/trips/"), {
    headers: authHeaders(token),
  });

  if (!response.ok) {
    throw new Error(
      await apiErrorMessage(response, "Could not load saved trip"),
    );
  }

  return response.json();
}

export async function saveTripItem(
  token: string,
  kind: string,
  itemId: number,
): Promise<SavedTripItem> {
  const response = await fetch(apiUrl("/api/trips/"), {
    method: "POST",
    headers: {
      ...authHeaders(token),
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      kind,
      item_id: itemId,
    }),
  });

  if (!response.ok) {
    throw new Error(
      await apiErrorMessage(response, "Could not save item"),
    );
  }

  return response.json();
}

export async function removeSavedTripItem(
  token: string,
  savedItemId: number,
): Promise<void> {
  const response = await fetch(
    apiUrl(`/api/trips/items/${savedItemId}/`),
    {
      method: "DELETE",
      headers: authHeaders(token),
    },
  );

  if (!response.ok) {
    throw new Error(
      await apiErrorMessage(response, "Could not remove item"),
    );
  }
}