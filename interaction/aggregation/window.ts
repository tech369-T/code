import { InteractionEvent } from "../registry/events";
import { InteractionContext } from "../context/context";

export interface InteractionWindow {
  session_id: string;
  window_id: number;

  start_timestamp: number;
  end_timestamp: number;

  interactions: InteractionEvent[];
  contexts: InteractionContext[];
}
