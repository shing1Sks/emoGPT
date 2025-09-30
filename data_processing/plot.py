# pip install tiktoken
import json
import os
import tiktoken
import matplotlib.pyplot as plt

file_path = "output.jsonl"
output_dir = "graphs"
os.makedirs(output_dir, exist_ok=True)

# choose model or fallback encoding
MODEL = "gpt-3.5-turbo"  # or "gpt-4o" / whichever you target
try:
    enc = tiktoken.encoding_for_model(MODEL)
except Exception:
    enc = tiktoken.get_encoding("cl100k_base")

def token_count(s: str) -> int:
    return len(enc.encode(s))

instructions = []
response_tokens = []
emoji_response_tokens = []

with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line.strip())
        instr = data.get("instruction", "")
        resp = data.get("response", "")
        eresp = data.get("emoji_response", "")

        instructions.append(instr)
        response_tokens.append(token_count(resp))
        emoji_response_tokens.append(token_count(eresp))

# plotting function (same as yours but using token counts)
def plot_graph(indices, suffix):
    x = list(range(len(indices)))
    plt.figure(figsize=(12, 6))
    plt.bar([i - 0.2 for i in x], [response_tokens[i] for i in indices], width=0.4, label="Normal Response")
    plt.bar([i + 0.2 for i in x], [emoji_response_tokens[i] for i in indices], width=0.4, label="Emoji Response")
    plt.xticks(x, [f"Q{i+1}" for i in indices], rotation=45)
    plt.xlabel("Instructions")
    plt.ylabel("Token Count (model tokens)")
    plt.title(f"Token Comparison: Emoji vs Normal ({suffix})")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, f"token_comparison_{suffix}.png"))
    plt.close()
