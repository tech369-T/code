import { InteractionEvent } from "../registry/events";
import { InteractionRoutes } from "./routes";

export function routeInteraction(event: InteractionEvent) {
  const target = InteractionRoutes[event.type];
  return {
    target,
    payload: event,
  };
}
