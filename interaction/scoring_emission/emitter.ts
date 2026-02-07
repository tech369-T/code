import { ScoredWindowSignal } from "./signals";

type ScoreHandler = (signal: ScoredWindowSignal) => void;

const subscribers: ScoreHandler[] = [];

export function subscribeScore(handler: ScoreHandler) {
  subscribers.push(handler);
}

export function emitScoredWindow(
  signal: ScoredWindowSignal
) {
  for (const handler of subscribers) {
    handler(signal);
  }
}
