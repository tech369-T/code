import { WindowScore } from "../scoring/scorer";
import { ClassifiedState } from "../state/state";

export interface ScoredWindowSignal {
  score: WindowScore;
  state: ClassifiedState;
  timestamp: number;
}
