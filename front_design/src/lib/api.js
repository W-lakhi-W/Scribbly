const apiBaseUrl =
  import.meta.env.VITE_API_BASE_URL ||
  (import.meta.env.DEV ? "http://127.0.0.1:8000" : "");

export function apiUrl(path) {
  if (!apiBaseUrl) {
    throw new Error("VITE_API_BASE_URL must be configured for production.");
  }

  return `${apiBaseUrl.replace(/\/+$/, "")}/${path.replace(/^\/+/, "")}`;
}
