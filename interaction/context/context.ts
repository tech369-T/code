import { InteractionType } from "../registry/types";

export type Continuity =
  | "fresh"
  | "continuous"
  | "interrupted";

export interface InteractionContext {
  session_id: string;
  sequence_id: number;

  continuity: Continuity;

  previous_interaction_type?: InteractionType;
  time_since_last_ms?: number;
}
