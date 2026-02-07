import { InteractionType } from "./types";
import { InteractionMedium } from "./mediums";

export interface InteractionEvent {
  interaction_id: string;
  session_id: string;

  type: InteractionType;
  medium: InteractionMedium;

  timestamp: number;
  duration_ms?: number;

  raw: Record<string, unknown>;
  metadata?: Record<string, unknown>;
}
