import { anthropic } from "@ai-sdk/anthropic";
import { Agent } from "@mastra/core/agent";
import { lookupBooking } from "../tools/booking";

export const supportAgent = new Agent({
  name: "Ride support",
  instructions:
    "Help riders check a booking. Never invent a driver or an ETA; use the lookup tool.",
  model: anthropic("claude-sonnet-4-5"),
  tools: { lookupBooking },
});
