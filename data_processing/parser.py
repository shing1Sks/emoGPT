import os
import time
import json
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Models to use
PRIMARY_MODEL = "gemma2-9b-it"
FALLBACK_MODEL = "llama-3.1-8b-instant"

# Rate limits (tokens per minute). We'll throttle requests to stay safe.
MAX_TPM = 14000  # for gemma2
TOKENS_PER_REQUEST = 300  # rough estimate (input + output)
SAFETY_MARGIN = 0.8  # stay below hard cap

REQUESTS_PER_MINUTE = int(MAX_TPM / TOKENS_PER_REQUEST * SAFETY_MARGIN)

INPUT_FILE = "dataset.jsonl"
OUTPUT_FILE = "output.jsonl"
PROGRESS_FILE = "progress.txt"

# Manual batch size before pausing
BATCH_SIZE = 5


def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return int(f.read().strip())
    return 0


def save_progress(idx):
    with open(PROGRESS_FILE, "w") as f:
        f.write(str(idx))


def call_groq(model, prompt):
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are EmoGPT ji. Convert answers into emoji-heavy style. Use emojis as much as possible but keep some short words for clarity. I want emoji answers! Objective is to minimize token count while making sentences while keeping factual accuracy,clarity and coherence!"},
                {"role": "user", "content": prompt}
            ],
            max_tokens=100,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"[ERROR with {model}] {e}")
        return None


# PRIMARY_MODEL = FALLBACK_MODEL  # Switch to fallback model for primary

def process_dataset():
    start_idx = load_progress()
    go_automatic = False
    print(f"Resuming from line {start_idx}...")
    batch_size = BATCH_SIZE
    with open(INPUT_FILE, "r", encoding="utf-8") as infile, \
         open(OUTPUT_FILE, "a", encoding="utf-8") as outfile:

        for idx, line in enumerate(infile):
            if idx < start_idx:
                continue

            try:
                data = json.loads(line)
                instruction = data["instruction"]
                response = data["response"]

                prompt = f"""Instruction: {instruction}\nAnswer: {response}\n\nYou are EmoGPT ji.
                Your job is to rewrite answers in a emoji-way. 
                Follow these rules:
                    1. Use emojis to resond to keep answers short and clear. 
                    2. Do **not** use bold, italics, markdown, or special formatting. Plain text + emojis only. 
                    3. Use emojis that **directly represent the concept** (e.g., 🐫 for camel, 🎂 for birthday, 📱 for phone). 
                    4. Maintain factual accuracy, don’t replace names/numbers with emojis. 
                    5. Make sure the answer is still understandable and relevant. 
                    6. Be concise and to the point, avoid unnecessary words.
                    """

                # Try primary model
                emoji_response = call_groq(PRIMARY_MODEL, prompt)

                # Fallback if needed
                if not emoji_response:
                    print("Falling back to secondary model...")
                    emoji_response = call_groq(FALLBACK_MODEL, prompt)

                if not emoji_response:
                    print(f"Skipping line {idx}, both models failed.")
                    continue

                # Save output
                output_obj = {
                    "instruction": instruction,
                    "response": response,
                    "emoji_response": emoji_response
                }
                outfile.write(json.dumps(output_obj, ensure_ascii=False) + "\n")

                # Save progress
                save_progress(idx + 1)

                # Respect rate limits
                if (idx + 1) % REQUESTS_PER_MINUTE == 0:
                    print("Sleeping 60s to respect rate limits...")
                    time.sleep(60)

                # Manual checkpoint after batch
                if (idx + 1 - start_idx) % batch_size == 0:
                    print(f"\n✅ Processed {idx + 1 - start_idx} samples in this run.")
                    if go_automatic:
                        continue
                    user_input = input("Press ENTER to continue, 'q' to quit, type 'A' to go automatic or type a number to change batch size: ").strip()
                    if user_input.lower() == "q":
                        print("Exiting as requested.")
                        return
                    elif user_input.lower() == "a":
                        go_automatic = True
                        print("⚙️ Going automatic mode. Continuing without further prompts...")
                    elif user_input.isdigit():
                        batch_size = int(user_input)
                        print(f"⚙️ Updated batch size to {batch_size}. Continuing...")

            except Exception as e:
                print(f"[ERROR line {idx}] {e}")
                continue


if __name__ == "__main__":
    process_dataset()
