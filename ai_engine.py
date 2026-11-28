
import requests

# Ollama configuration
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "qwen2.5:1.5b"


def generate_text(prompt):
    """
    Send a prompt to the local Ollama model
    and return the generated response.
    """
    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        return result.get("response", "").strip()

    except requests.exceptions.ConnectionError:
        return "AI service error: Cannot connect to Ollama. Check whether Ollama is running."

    except requests.exceptions.Timeout:
        return "AI service error: Ollama request timed out."

    except requests.exceptions.RequestException as error:
        return f"AI service error: {error}"

    except (ValueError, KeyError) as error:
        return f"AI response error: {error}"


def generate_public_reply(comment):
    """
    Generate a short public Instagram comment reply.
    """

    prompt = f"""
You are InstaAI, a friendly Instagram brand assistant.

Instagram comment:
"{comment}"

Write a short public reply.

Rules:
- Maximum 25 words.
- Friendly and engaging.
- Natural language.
- Avoid repetitive phrases.
- Use emojis only when appropriate.
- Do not invent product information.
- Return only the reply.
"""

    return generate_text(prompt)


def generate_dm_reply(comment):
    """
    Generate a separate private Instagram DM draft.
    """

    prompt = f"""
You are InstaAI, a helpful customer support assistant.

Someone commented this on our Instagram post:
"{comment}"

Write a separate private DM draft.

Rules:
- Sound personal and welcoming.
- Be conversational.
- Offer help where appropriate.
- Do not invent prices, discounts or product details.
- Do not claim that a purchase has been completed.
- Maximum 60 words.
- Return only the message.
"""

    return generate_text(prompt)


def generate_reply(comment):
    """
    Backward-compatible public reply function.
    """

    return generate_public_reply(comment)


# Standalone testing
if __name__ == "__main__":

    sample = input("Enter an Instagram comment: ").strip()

    if not sample:
        print("Please enter a comment.")
    else:
        print("\nGenerating public reply...")

        public_reply = generate_public_reply(sample)

        print("\nPUBLIC REPLY:")
        print(public_reply)

        print("\nGenerating private DM draft...")

        private_dm = generate_dm_reply(sample)

        print("\nPRIVATE DM DRAFT:")
        print(private_dm)
