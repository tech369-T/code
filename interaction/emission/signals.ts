import { InteractionWindow } from "../aggregation/window";

export interface FinalizedWindowSignal {
  session_id: string;
  window_id: number;

  start_timestamp: number;
  end_timestamp: number;
  duration_ms: number;

  interaction_count: number;

  window: InteractionWindow;
}
