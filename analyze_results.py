import json

# Load results
with open("emoji_test_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

models = ["openai/gpt-oss-20b", "qwen/qwen3-32b"]

print("="*80)
print("EMOJI CONVERSION ANALYSIS")
print("="*80)

for model in models:
    print(f"\n{'='*80}")
    print(f"MODEL: {model}")
    print(f"{'='*80}\n")
    
    total_samples = len(results)
    successful = 0  # Token reduction achieved
    failed = 0      # Token increase
    neutral = 0     # No change
    
    total_original_tokens = 0
    total_emoji_tokens = 0
    total_reduction = 0
    
    problems = {
        "short_answers": [],  # Original < 10 tokens but got worse
        "excessive_increase": [],  # Increase > 50%
        "decorative_emojis": []  # Likely decorative based on increase
    }
    
    for sample in results:
        sample_id = sample["sample_id"]
        original_tokens = sample["original_tokens"]
        model_data = sample["models"][model]
        
        emoji_tokens = model_data["emoji_tokens"]
        reduction = model_data["reduction"]
        reduction_pct = model_data["reduction_pct"]
        
        total_original_tokens += original_tokens
        total_emoji_tokens += emoji_tokens
        total_reduction += reduction
        
        if reduction > 0:
            successful += 1
        elif reduction < 0:
            failed += 1
            
            # Categorize problems
            if original_tokens < 10:
                problems["short_answers"].append({
                    "id": sample_id,
                    "instruction": sample["instruction"],
                    "original": sample["original_response"],
                    "emoji": model_data["emoji_response"],
                    "original_tokens": original_tokens,
                    "emoji_tokens": emoji_tokens,
                    "reduction_pct": reduction_pct
                })
            
            if reduction_pct < -50:
                problems["excessive_increase"].append({
                    "id": sample_id,
                    "instruction": sample["instruction"],
                    "reduction_pct": reduction_pct
                })
        else:
            neutral += 1
    
    # Summary statistics
    success_rate = (successful / total_samples) * 100
    avg_reduction = total_reduction / total_samples
    avg_reduction_pct = (total_reduction / total_original_tokens) * 100 if total_original_tokens > 0 else 0
    
    print(f"📊 OVERALL STATISTICS:")
    print(f"  Total Samples: {total_samples}")
    print(f"  ✅ Successful (reduced tokens): {successful} ({success_rate:.1f}%)")
    print(f"  ❌ Failed (increased tokens): {failed} ({(failed/total_samples)*100:.1f}%)")
    print(f"  ➖ Neutral (no change): {neutral} ({(neutral/total_samples)*100:.1f}%)")
    print(f"\n  Total Original Tokens: {total_original_tokens}")
    print(f"  Total Emoji Tokens: {total_emoji_tokens}")
    print(f"  Net Reduction: {total_reduction} tokens ({avg_reduction_pct:.1f}%)")
    print(f"  Average Reduction per Sample: {avg_reduction:.1f} tokens")
    
    print(f"\n❌ PROBLEM ANALYSIS:")
    print(f"  Short Answer Failures: {len(problems['short_answers'])}")
    print(f"  Excessive Increases (>50%): {len(problems['excessive_increase'])}")
    
    if problems["short_answers"]:
        print(f"\n  Top Short Answer Failures:")
        for p in problems["short_answers"][:5]:
            print(f"    Sample #{p['id']}: {p['original_tokens']}→{p['emoji_tokens']} tokens ({p['reduction_pct']:.0f}%)")
            print(f"      Original: {p['original']}")
            print(f"      Emoji: {p['emoji']}")
    
    if problems["excessive_increase"]:
        print(f"\n  Excessive Increases (>50%):")
        for p in problems["excessive_increase"]:
            print(f"    Sample #{p['id']}: {p['reduction_pct']:.0f}% increase")
            print(f"      {p['instruction']}")

print(f"\n{'='*80}")
print("CONCLUSION")
print(f"{'='*80}\n")

# Compare models
gpt_success = sum(1 for s in results if s["models"]["openai/gpt-oss-20b"]["reduction"] > 0)
qwen_success = sum(1 for s in results if s["models"]["qwen/qwen3-32b"]["reduction"] > 0)

gpt_total_reduction = sum(s["models"]["openai/gpt-oss-20b"]["reduction"] for s in results)
qwen_total_reduction = sum(s["models"]["qwen/qwen3-32b"]["reduction"] for s in results)

num_samples = len(results)
print(f"Model Comparison:")
print(f"  GPT OSS 20B: {gpt_success}/{num_samples} successes, {gpt_total_reduction} total token reduction")
print(f"  Qwen 32B: {qwen_success}/{num_samples} successes, {qwen_total_reduction} total token reduction")
print(f"\nBetter Model: {'GPT OSS 20B' if gpt_total_reduction > qwen_total_reduction else 'Qwen 32B'}")

gpt_total_orig = sum(s["original_tokens"] for s in results)
qwen_total_orig = sum(s["original_tokens"] for s in results)
gpt_reduction_pct = (gpt_total_reduction / gpt_total_orig * 100) if gpt_total_orig > 0 else 0
qwen_reduction_pct = (qwen_total_reduction / qwen_total_orig * 100) if qwen_total_orig > 0 else 0

print(f"\n🎯 GOAL ACHIEVEMENT:")
best_model = "GPT OSS 20B" if gpt_total_reduction > qwen_total_reduction else "Qwen 32B"
best_reduction = max(gpt_total_reduction, qwen_total_reduction)
best_pct = max(gpt_reduction_pct, qwen_reduction_pct)

if best_reduction > 0 and best_pct > 20:
    print(f"  ✅ SUCCESS - {best_model} achieved {best_reduction} token reduction ({best_pct:.1f}%)")
    print(f"  Winning model: {best_model}")
elif best_reduction > 0 and best_pct > 10:
    print(f"  ⚠️  MODERATE SUCCESS - {best_reduction} token reduction ({best_pct:.1f}%)")
    print(f"  Better model: {best_model}, but needs improvement")
elif best_reduction > 0:
    print(f"  ⚠️  MINIMAL SUCCESS - Only {best_reduction} token reduction ({best_pct:.1f}%)")
else:
    print(f"  ❌ FAILED - Net token increase, not reduction")

# Category breakdown
print(f"\n📈 BY ANSWER LENGTH:")
short = [s for s in results if s["original_tokens"] < 15]
medium = [s for s in results if 15 <= s["original_tokens"] < 50]
long_ans = [s for s in results if s["original_tokens"] >= 50]

if short:
    short_gpt_reduction = sum(s["models"]["openai/gpt-oss-20b"]["reduction"] for s in short)
    print(f"  Short (<15 tokens, n={len(short)}): GPT avg reduction = {short_gpt_reduction/len(short):.1f} tokens")
if medium:
    med_gpt_reduction = sum(s["models"]["openai/gpt-oss-20b"]["reduction"] for s in medium)
    print(f"  Medium (15-50 tokens, n={len(medium)}): GPT avg reduction = {med_gpt_reduction/len(medium):.1f} tokens")
if long_ans:
    long_gpt_reduction = sum(s["models"]["openai/gpt-oss-20b"]["reduction"] for s in long_ans)
    print(f"  Long (50+ tokens, n={len(long_ans)}): GPT avg reduction = {long_gpt_reduction/len(long_ans):.1f} tokens")

