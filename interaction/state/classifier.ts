import { WindowScore } from "../scoring/scorer";
import { ClassifiedState } from "./state";

export function classifyState(
  score: WindowScore
): ClassifiedState {
  if (score.confidence_score >= 0.75) {
    return { state: "clear", confidence: score.confidence_score };
  }

  if (score.confidence_score >= 0.45) {
    return { state: "forming", confidence: score.confidence_score };
  }

  return { state: "confused", confidence: score.confidence_score };
}
