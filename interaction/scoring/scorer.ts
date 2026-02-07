import { FinalizedWindowSignal } from "../emission/signals";
import { WindowMetrics } from "./metrics";

export interface WindowScore {
  friction_score: number;   // 0 → smooth, 1 → high friction
  confidence_score: number; // 0 → low, 1 → high
}

function extractMetrics(
  signal: FinalizedWindowSignal
): WindowMetrics {
  const duration = signal.duration_ms;
  const count = signal.interaction_count;

  const avgGap =
    count > 1 ? duration / count : duration;

  return {
    duration_ms: duration,
    interaction_count: count,
    avg_interaction_gap_ms: avgGap,
  };
}

export function scoreWindow(
  signal: FinalizedWindowSignal
): WindowScore {
  const m = extractMetrics(signal);

  let friction = 0;

  if (m.duration_ms > 3000) friction += 0.3;
  if (m.interaction_count > 10) friction += 0.3;
  if (m.avg_interaction_gap_ms > 800) friction += 0.4;

  friction = Math.min(1, friction);

  return {
    friction_score: friction,
    confidence_score: 1 - friction,
  };
}
