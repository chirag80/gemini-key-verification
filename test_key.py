from google import genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ---------------------------------------------------------
# API KEY LOADED FROM .env FILE
# ---------------------------------------------------------
MY_API_KEY = os.getenv("MY_API_KEY")
def test_new_model():
    print("Testing connection to 'gemini-2.5-flash'...")

    try:
        # 1. Use the NEW library client
        client = genai.Client(api_key=MY_API_KEY)

        # 2. Use the exact model name from YOUR list
        response = client.models.generate_content(
            model="gemini-2.5-pro", 
            contents="Reply with: 'Connection Successful!'"
        )

        # 3. Success
        print("\n✅ SUCCESS!")
        print(f"AI Response: {response.text}")

    except Exception as e:
        print("\n❌ Error:")
        print(e)
        
        # TROUBLESHOOTING TIP:
        # If '2.5-flash' says "Quota Exceeded" or "Limit 0", 
        # change the model name in the code to: "gemini-2.0-flash-lite"
        # (Lite models usually have the most open free tier).

if __name__ == "__main__":
    test_new_model()