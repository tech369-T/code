export type IntentState =
  | "clear"
  | "forming"
  | "confused";

export interface ClassifiedState {
  state: IntentState;
  confidence: number;
}
