import { createTool } from "@mastra/core/tools";
import { z } from "zod";

const TOOLS_API_URL = process.env.TOOLS_API_URL ?? "http://localhost:8080";

export const lookupBooking = createTool({
  id: "lookup-booking",
  description: "Look up a ride booking by its reference",
  inputSchema: z.object({ bookingRef: z.string() }),
  execute: async ({ context }) => {
    const reply = await fetch(`${TOOLS_API_URL}/get_booking`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ booking_ref: context.bookingRef }),
    });
    return reply.json();
  },
});
