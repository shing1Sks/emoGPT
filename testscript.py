import json
import os
import re
from dotenv import load_dotenv
from groq import Groq
import tiktoken

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Token counter
try:
    enc = tiktoken.encoding_for_model("gpt-3.5-turbo")
except Exception:
    enc = tiktoken.get_encoding("cl100k_base")

def count_tokens(text):
    return len(enc.encode(text))

def strip_thinking_tags(text):
    """Remove <think>...</think> tags from response"""
    return re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL).strip()

PROMPT = """Task: Reduce token count while preserving all information. Use abbreviations first, emojis second.

CRITICAL: Each emoji = 2-4 tokens, NOT 1 token. Only use emojis when they replace MULTIPLE words.

Decision Rules (STRICTLY FOLLOW):
1. If original < 15 tokens → DO NOT USE EMOJIS. Keep as-is OR abbreviations only (&, vs, pts, etc.)
2. If original 15-50 tokens → MUST use emojis for multi-word concepts (e.g., "energy and hydration" → 🔋 & 💦)
3. If original > 50 tokens → AGGRESSIVE emoji use required. Replace all multi-word phrases with emojis.

ABSOLUTE RULES:
- If answer is 1-3 words → return unchanged
- If answer is 15+ tokens → you MUST use at least 2-3 emojis to replace verbose phrases
- Each emoji should replace 2+ words to justify its token cost

Reduction Strategies (in priority order):
1. Remove filler words: "Make sure you get" → "Get"
2. Abbreviate: "versus" → "vs", "points" → "pts", "episode" → "ep"
3. Replace verbose phrases with emojis: "was born on" → "📅", "for a long time" → "⏰"
4. Remove redundant explanations
5. Use symbols: "and" → "&", "to" → "→"

What NOT to do:
❌ Replace single technical terms with emojis: "arts, fashion, media" → keep as text, emojis are LONGER
❌ Add decorative emojis that don't replace text
❌ Replace proper names with emojis
❌ Use emojis on already-short answers
❌ Add explanatory text or greetings

Good Examples:
✅ SHORT (keep unchanged):
"Tope" → "Tope" (1 word, no change)
"Paul Newman" → "Paul Newman" (2 words, no change)
"Gudok is string, Cantaro is percussion." → "Gudok is string, Cantaro is percussion." (11 tokens, NO emojis)

✅ MEDIUM (15-50 tokens, use 2-3 emojis):
"She directed Oathkeeper and First of His Name the fourth and fifth episodes of season four"
   → "Directed 🎬 Oathkeeper & First of His Name (eps 4 & 5, S4)"
   (Used 🎬 for "directed", abbreviated)

"No, lilies are toxic to cats if consumed and should not be kept in a household with cats"
   → "No, lilies toxic to 🐱 if eaten ☠️. Keep away from cats."
   (Used 🐱 for "cats" and ☠️ for "toxic/dangerous")

✅ LONG (50+ tokens, aggressive emoji use):
"Camels use the fat in their humps to keep them filled with energy and hydration for long periods of time."
   → "🐫 use fat in humps → 🔋 & 💦 for ⏰"
   (3 emojis: 🐫=camel, 🔋💦=energy/hydration, ⏰=long time)

Bad Examples:
❌ "Tope" → "Tope 🐟" (WRONG: added emoji to 1-word answer)
❌ "Paul Newman" → "Paul Newman played..." (WRONG: expanded short answer)
❌ "Perseus" → "Perseus 🛡️" (WRONG: added emoji to 1-word answer)
❌ "arts, fashion, media" → "🎨👗📢" (WRONG: emojis = more tokens than text)
❌ "John Smith was born on..." → "👨 📅..." (WRONG: proper name doesn't need emoji)

CRITICAL REMINDERS:
- Short answers (< 15 tokens) = ZERO emojis. Use abbreviations only.
- Medium/Long answers (15+ tokens) = MUST use emojis to replace multi-word phrases.
- Don't be shy with emojis on long answers - they save significant tokens!

Output ONLY the converted response."""

# Load sample data from dataset
NUM_SAMPLES = 50
samples = []
with open("data_processing/dataset.jsonl", "r", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i >= NUM_SAMPLES:
            break
        data = json.loads(line)
        samples.append(data)

models = ["openai/gpt-oss-20b", "qwen/qwen3-32b"]

# Store results
results = []

for idx, sample in enumerate(samples):
    instruction = sample["instruction"]
    response = sample["response"]
    original_tokens = count_tokens(response)
    
    print(f"\n{'='*80}")
    print(f"SAMPLE {idx + 1}/{NUM_SAMPLES}")
    print(f"{'='*80}")
    print(f"Instruction: {instruction}")
    print(f"Original Response: {response}")
    print(f"Original Tokens: {original_tokens}")
    print(f"\n{'-'*80}")
    
    user_message = f"Instruction: {instruction}\nOriginal Answer: {response}"
    
    sample_result = {
        "sample_id": idx + 1,
        "instruction": instruction,
        "original_response": response,
        "original_tokens": original_tokens,
        "models": {}
    }
    
    for model in models:
        # Set reasoning_effort based on model
        reasoning_effort = "none" if "qwen" in model else "low"
        
        completion = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.3,
            reasoning_effort=reasoning_effort
        )
        
        raw_response = completion.choices[0].message.content
        emoji_response = strip_thinking_tags(raw_response)
        emoji_tokens = count_tokens(emoji_response)
        reduction = original_tokens - emoji_tokens
        reduction_pct = (reduction / original_tokens * 100) if original_tokens > 0 else 0
        
        print(f"\n[{model}]")
        print(f"Emoji Response: {emoji_response}")
        print(f"Emoji Tokens: {emoji_tokens}")
        print(f"Reduction: {reduction} tokens ({reduction_pct:.1f}%)")
        
        sample_result["models"][model] = {
            "emoji_response": emoji_response,
            "emoji_tokens": emoji_tokens,
            "reduction": reduction,
            "reduction_pct": reduction_pct
        }
    
    results.append(sample_result)
    print(f"\n{'='*80}\n")

# Save results to file
with open("emoji_test_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"\n✅ Results saved to emoji_test_results.json")
