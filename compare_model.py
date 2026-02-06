import time
from google import genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ---------------------------------------------------------
# API KEY LOADED FROM .env FILE
# ---------------------------------------------------------
MY_API_KEY = os.getenv("MY_API_KEY") 

# A prompt that tests "nuance" and "empathy" (where Pro usually wins)
TEST_PROMPT = """
I am a first-year CS student at a hackathon. 
I am feeling overwhelmed and want to quit because my code is broken. 
Give me a short, 3-sentence pep talk that is specific to coding.
"""

def compare_models():
    client = genai.Client(api_key=MY_API_KEY)

    print(f"🧐 TESTING PROMPT:\n'{TEST_PROMPT.strip()}'\n")
    print("-" * 60)

    # -----------------------------------------------------
    # 1. TEST FLASH (The Fast One)
    # -----------------------------------------------------
    print("⚡ Asking Gemini 2.5 Flash (Free/Fast)...")
    start_time = time.time()
    try:
        response_flash = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=TEST_PROMPT
        )
        flash_text = response_flash.text
        flash_time = time.time() - start_time
    except Exception as e:
        flash_text = f"ERROR: {e}"
        flash_time = 0

    print(f"✅ Flash Finished in {flash_time:.2f} seconds.\n")

    # -----------------------------------------------------
    # 2. TEST PRO (The Smart One)
    # -----------------------------------------------------
    print("🧠 Asking Gemini 2.5 Pro (Paid/Smart)...")
    start_time = time.time()
    try:
        response_pro = client.models.generate_content(
            model="gemini-2.5-pro", 
            contents=TEST_PROMPT
        )
        pro_text = response_pro.text
        pro_time = time.time() - start_time
    except Exception as e:
        pro_text = f"ERROR: {e}"
        pro_time = 0

    print(f"✅ Pro Finished in {pro_time:.2f} seconds.\n")

    # -----------------------------------------------------
    # 3. THE COMPARISON
    # -----------------------------------------------------
    print("=" * 60)
    print("⚡ GEMINI FLASH RESPONSE:")
    print(flash_text.strip())
    print("-" * 60)
    print("🧠 GEMINI PRO RESPONSE:")
    print(pro_text.strip())
    print("=" * 60)

if __name__ == "__main__":
    compare_models()