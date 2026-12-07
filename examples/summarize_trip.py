import asyncio

from anthropic import AsyncAnthropic

client = AsyncAnthropic()


async def summarize(trip: dict) -> str:
    reply = await client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        messages=[{"role": "user", "content": f"Summarize this trip for the rider: {trip}"}],
    )
    return reply.content[0].text


if __name__ == "__main__":
    print(asyncio.run(summarize({"from": "SFO", "to": "Ferry Building", "fare": 48.2})))
