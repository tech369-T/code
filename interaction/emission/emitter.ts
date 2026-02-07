import { InteractionWindow } from "../aggregation/window";
import { FinalizedWindowSignal } from "./signals";

type EmitHandler = (signal: FinalizedWindowSignal) => void;

const subscribers: EmitHandler[] = [];

export function subscribe(handler: EmitHandler) {
  subscribers.push(handler);
}

export function emitFinalizedWindow(
  window: InteractionWindow
) {
  const signal: FinalizedWindowSignal = {
    session_id: window.session_id,
    window_id: window.window_id,

    start_timestamp: window.start_timestamp,
    end_timestamp: window.end_timestamp,
    duration_ms:
      window.end_timestamp - window.start_timestamp,

    interaction_count: window.interactions.length,
    window,
  };

  for (const handler of subscribers) {
    handler(signal);
  }
}
