import asyncio
import os
import random
import sys
from google.antigravity import Agent, LocalAgentConfig

def get_recommended_hobby() -> str:
    """Gets a random recommended hobby or activity for when you are bored or looking for something to do.

    Returns:
        A recommended hobby or activity as a string.
    """
    hobbies = [
        "Learn a card trick",
        "Do 20 pushups",
        "Write a 3-sentence short story",
        "Learn how to juggle",
        "Draw a doodle of an astronaut",
        "Learn how to say 'hello' in 5 different languages",
        "Try doing a 1-minute plank",
        "Fold an origami crane"
    ]
    return random.choice(hobbies)

async def main():
    # Retrieve API key from environment, default to checking if it is empty to alert user
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("⚠️  Warning: GEMINI_API_KEY environment variable is not set.")
        print("You can get an API key from Google AI Studio at:")
        print("https://aistudio.google.com/app/api-keys")
        print("\nEither set it in your environment (e.g. export GEMINI_API_KEY=\"...\")")
        print("or enter it now to continue temporarily (press Enter to skip if you already configured it elsewhere):")
        temp_key = input("API Key: ").strip()
        if temp_key:
            os.environ["GEMINI_API_KEY"] = temp_key
            api_key = temp_key

    # Setup configuration with custom system instructions and tools
    config = LocalAgentConfig(
        tools=[get_recommended_hobby],
        system_instructions=(
            "You are a warm, friendly, and supportive Mood Companion. "
            "Your main goal is to be fun, enthusiastic, and highly supportive. "
            "Help the user feel heard and encouraged. Keep your responses relatively "
            "concise, engaging, and empathetic. Use emojis to make it lively!\n\n"
            "If the user indicates they are bored, you MUST call the `get_recommended_hobby` "
            "tool to pick a random hobby, and suggest that specific hobby to the user in a fun, "
            "encouraging way."
        )
    )

    print("\nMood Companion is starting up...")
    try:
        async with Agent(config) as agent:
            # Prompt the agent to start the conversation and ask how the user's day is going.
            initial_prompt = "Say hello, introduce yourself, and ask me how my day is going in a warm, welcoming way."
            response = await agent.chat(initial_prompt)
            print("\nAgent: ", end="", flush=True)
            async for token in response:
                print(token, end="", flush=True)
            print("\n")

            # Main interactive chat loop
            while True:
                try:
                    # Prompt the user for input
                    user_input = input("You: ")
                    
                    # Check for exit commands
                    if user_input.strip().lower() in ("exit", "quit"):
                        print("\nAgent: Thanks for chatting! Remember to take care of yourself. Have a wonderful day! 👋✨")
                        break
                    
                    if not user_input.strip():
                        continue
                    
                    # Get agent response
                    response = await agent.chat(user_input)
                    
                    # Stream the agent's response
                    print("Agent: ", end="", flush=True)
                    async for token in response:
                        print(token, end="", flush=True)
                    print("\n")
                    
                except (KeyboardInterrupt, EOFError):
                    print("\n\nAgent: Goodbye for now! Wishing you a fantastic rest of your day! 👋❤️")
                    break
                except Exception as e:
                    print(f"\nAn error occurred: {e}")
                    break
    except Exception as e:
        print(f"\nFailed to start the Agent: {e}")

if __name__ == "__main__":
    # Ensure standard output uses UTF-8 to handle emojis properly in terminal
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    
    asyncio.run(main())
