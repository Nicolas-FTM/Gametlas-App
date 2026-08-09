/**
 * _layout.tsx
 *
 * Root layout for Expo Router. Fase 0: single stack, no auth guard yet
 * (auth routing arrives in Fase 2).
 */
import { Stack } from "expo-router";

export default function RootLayout() {
  return <Stack screenOptions={{ headerShown: false }} />;
}
