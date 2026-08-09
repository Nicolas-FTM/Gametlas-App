/**
 * api.ts
 *
 * Thin fetch wrapper for calls to the Gametlas backend.
 *
 * Provides:
 * - getApiBaseUrl(): resolves the backend URL from env config
 * - checkHealth(): calls GET /api/v1/health
 *
 * Example:
 *   const status = await checkHealth();
 */
// ============================================================================
// Config
// ============================================================================
const API_BASE_URL = process.env.EXPO_PUBLIC_API_URL ?? "http://localhost:8000";

// ============================================================================
// Types
// ============================================================================
export interface HealthResponse {
  status: string;
  environment: string;
}

// ============================================================================
// Requests
// ============================================================================
export async function checkHealth(): Promise<HealthResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/health`);

  if (!response.ok) {
    throw new Error(`Health check failed with status ${response.status}`);
  }

  return response.json();
}
