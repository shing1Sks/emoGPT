# EmoGPT: Exploring Emoji-Driven Efficiency in LLMs

## Objective

EmoGPT is an experimental project that investigates how the use of emojis can surprisingly enhance the efficiency of Large Language Models (LLMs). The core idea is to explore whether encoding information with emojis can reduce token count, lower inference latency, and decrease computational costs—without sacrificing model performance or expressiveness.

## Motivation

- **Token Efficiency:** Emojis often represent complex concepts or emotions in a single character, potentially reducing the number of tokens required for communication.
- **Cost Reduction:** Fewer tokens can mean lower API usage costs and faster inference times, making LLMs more accessible and scalable.
- **Novel Communication:** This project explores the boundaries of language, compression, and meaning in the context of LLMs.

## Project Structure

```
.
├── data_processing/
│   ├── convert.py           # Emoji conversion scripts
│   ├── dataset.jsonl        # Raw dataset
│   ├── output.jsonl         # Processed dataset
│   ├── parser.py            # Data parsing utilities
│   ├── plot.py              # Visualization scripts
│   ├── requirements.txt     # Python dependencies
│   └── graphs/              # Token comparison plots
├── training/
│   ├── train.ipynb          # Model training notebook
│   ├── dataset.jsonl        # Training data
│   └── lora_model/          # LoRA adapter and tokenizer files
└── README.md                # Project overview (this file)
```

## Key Components

- **Data Processing:** Scripts for converting and parsing datasets, including emoji encoding and token analysis.
- **Visualization:** Plots comparing token usage with and without emojis.
- **Model Training:** Fine-tuning LLMs (with LoRA adapters) to understand and generate emoji-encoded text.

## How to Use

1. **Install dependencies:**
   ```bash
   pip install -r data_processing/requirements.txt
   ```
2. **Process data:**
   Use scripts in `data_processing/` to convert and analyze datasets.
3. **Visualize results:**
   Run `plot.py` to generate token comparison graphs.
4. **Train models:**
   Use the notebook in `training/` to fine-tune and evaluate LLMs on emoji-encoded data.

## Results & Insights

- **Token Reduction:** Early experiments show that emoji-encoded text can significantly reduce token counts for certain tasks.
- **Latency & Cost:** Lower token counts translate to faster inference and reduced API costs.
- **Expressiveness:** Emojis can capture nuanced meanings, but require careful mapping and model adaptation.

## Future Work

- Expand emoji vocabulary and mappings.
- Evaluate on more tasks and languages.
- Explore user studies on comprehension and usability.

## Contributing

Contributions, ideas, and feedback are welcome! Please open issues or submit pull requests.

## License

MIT License
