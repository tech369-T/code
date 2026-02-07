import { InteractionEvent } from "../registry/events";
import { InteractionContext } from "../context/context";
import { InteractionWindow } from "./window";

const WINDOW_GAP_MS = 3000;

type WindowState = {
  currentWindow?: InteractionWindow;
  windowCounter: number;
};

const windowMemory = new Map<string, WindowState>();

export function aggregateInteraction(
  event: InteractionEvent,
  context: InteractionContext
): InteractionWindow | null {
  const state =
    windowMemory.get(event.session_id) ??
    { windowCounter: 0 };

  const now = event.timestamp;

  let window = state.currentWindow;

  if (
    !window ||
    (context.time_since_last_ms !== undefined &&
      context.time_since_last_ms > WINDOW_GAP_MS)
  ) {
    // close old window
    const finished = window ?? null;

    // start new window
    state.windowCounter += 1;
    window = {
      session_id: event.session_id,
      window_id: state.windowCounter,
      start_timestamp: now,
      end_timestamp: now,
      interactions: [],
      contexts: [],
    };

    state.currentWindow = window;
    windowMemory.set(event.session_id, state);

    return finished;
  }

  // continue existing window
  window.interactions.push(event);
  window.contexts.push(context);
  window.end_timestamp = now;

  state.currentWindow = window;
  windowMemory.set(event.session_id, state);

  return null;
}
