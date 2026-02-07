// interaction/interface/ingress.ts

import { InteractionEvent } from "../registry/events";

export interface InteractionIngress {
  publish(event: InteractionEvent): void;
}
