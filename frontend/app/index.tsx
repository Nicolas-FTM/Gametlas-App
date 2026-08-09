/**
 * index.tsx
 *
 * Fase 0 landing screen — calls the backend /health endpoint on mount and
 * displays the result. Confirms the mobile app and API can talk to each
 * other before any real feature is built.
 */
import { useEffect, useState } from "react";
import { StyleSheet, Text, View } from "react-native";

import { checkHealth, type HealthResponse } from "@/shared/services/api";

type LoadState = "loading" | "ok" | "error";

export default function HomeScreen() {
  const [state, setState] = useState<LoadState>("loading");
  const [health, setHealth] = useState<HealthResponse | null>(null);

  useEffect(() => {
    checkHealth()
      .then((result) => {
        setHealth(result);
        setState("ok");
      })
      .catch(() => setState("error"));
  }, []);

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Gametlas</Text>
      {state === "loading" && <Text>Checking backend connection…</Text>}
      {state === "ok" && health && (
        <Text style={styles.ok}>
          Backend status: {health.status} ({health.environment})
        </Text>
      )}
      {state === "error" && (
        <Text style={styles.error}>
          Could not reach the backend. Is it running on the expected URL?
        </Text>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
    gap: 12,
    padding: 24,
  },
  title: {
    fontSize: 28,
    fontWeight: "700",
  },
  ok: {
    color: "#2e7d32",
  },
  error: {
    color: "#c62828",
    textAlign: "center",
  },
});
