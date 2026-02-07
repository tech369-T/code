// interaction/interface/egress.ts

import { FinalizedWindowSignal } from "../emission/signals";
import { ScoredWindowSignal } from "../scoring_emission/signals";

export interface InteractionEgress {
  onWindowFinalized(
    handler: (signal: FinalizedWindowSignal) => void
  ): void;

  onStateComputed(
    handler: (signal: ScoredWindowSignal) => void
  ): void;
}
