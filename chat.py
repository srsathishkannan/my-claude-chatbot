import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()
history = []

print("Chat with Claude! Type 'quit' to exit.")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() == "quit":
        break
    history.append({"role": "user", "content": user_input})
    reply = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1000,
        messages=history,
    )
    text = reply.content[0].text
    history.append({"role": "assistant", "content": text})
    print(f"\nClaude: {text}")