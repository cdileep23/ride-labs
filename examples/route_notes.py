from anthropic import Anthropic

client = Anthropic()


def notes(route: str) -> str:
    reply = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=300,
        messages=[{"role": "user", "content": f"Write pickup notes for a driver on this route: {route}"}],
    )
    return reply.content[0].text


if __name__ == "__main__":
    print(notes("Union Square Hilton to SFO International Terminal"))
