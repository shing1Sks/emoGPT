import json

INPUT_FILE = "output.jsonl"      # your parsed dataset
OUTPUT_FILE = "standard.jsonl" 

def convert_to_qwen_format(input_file, output_file):
    messages = []

    with open(input_file, "r", encoding="utf-8") as infile:
        for line in infile:
            try:
                data = json.loads(line)
                instruction = data.get("instruction", "").strip()
                response = data.get("emoji_response", "").strip()
                print(f"Processing instruction: {instruction}")
                print(f"With response: {response}")


                messages.append({
                    "from": "human",
                    "value": instruction
                })
                messages.append({
                    "from": "gpt",
                    "value": response
                })
            except Exception as e:
                print(f"[ERROR] Skipping line due to error: {e}")
                continue

    # Write as a JSON array
    with open(output_file, "w", encoding="utf-8") as outfile:
        json.dump(messages, outfile, ensure_ascii=False, indent=4)

    print(f"Conversion done! Output saved to {output_file}")

if __name__ == "__main__":
    convert_to_qwen_format(INPUT_FILE, OUTPUT_FILE)
