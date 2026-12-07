from openai import OpenAI

client = OpenAI()


def summarize(trip: dict) -> str:
    reply = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": f"Summarize this trip for the rider: {trip}"}],
    )
    return reply.choices[0].message.content


if __name__ == "__main__":
    print(summarize({"from": "SFO", "to": "Ferry Building", "fare": 48.2}))
