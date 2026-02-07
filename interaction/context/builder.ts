import { InteractionContext } from "./context";
import { InteractionEvent } from "../registry/events";
import { InteractionType } from "../registry/types";

const CONTINUITY_THRESHOLD_MS = 2000;

type SessionState = {
  lastTimestamp?: number;
  lastType?: InteractionType;
  sequence: number;
};

const sessionMemory = new Map<string, SessionState>();

export function buildContext(
  event: InteractionEvent
): InteractionContext {
  const state =
    sessionMemory.get(event.session_id) ??
    { sequence: 0 };

  let continuity: InteractionContext["continuity"] = "fresh";
  let delta: number | undefined = undefined;

  if (state.lastTimestamp !== undefined) {
    delta = event.timestamp - state.lastTimestamp;

    continuity =
      delta <= CONTINUITY_THRESHOLD_MS
        ? "continuous"
        : "interrupted";
  }

  const nextSequence = state.sequence + 1;

  sessionMemory.set(event.session_id, {
    lastTimestamp: event.timestamp,
    lastType: event.type,
    sequence: nextSequence,
  });

  return {
    session_id: event.session_id,
    sequence_id: nextSequence,
    continuity,
    previous_interaction_type: state.lastType,
    time_since_last_ms: delta,
  };
}
