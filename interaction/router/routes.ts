import { InteractionType } from "../registry/types";

export const InteractionRoutes: Record<InteractionType, string> = {
  INPUT: "signal-engine",
  NAVIGATION: "attention-engine",
  INTERRUPTION: "trust-engine",
  CONFIRMATION: "decision-engine",
  EXPLORATION: "knowledge-engine",
};
