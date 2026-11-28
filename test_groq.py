
from groq import Groq
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API key not found! Check your .env file.")
else:
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL"),
            messages=[
                {
                    "role": "user",
                    "content": "Explain Artificial Intelligence in two sentences."
                }
            ],
            temperature=0.3
        )

        print("\nGroq API Connected Successfully!")
        print("\nAI Response:")
        print(response.choices[0].message.content)

    except Exception as e:
        print("API Error:", e)
