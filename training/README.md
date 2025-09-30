# EmoGPTji: Fine-Tuning Qwen3-4B-Instruct for Emoji Responses

This project demonstrates how to fine-tune the Qwen3-4B-Instruct language model using the [Unsloth](https://github.com/unslothai/unsloth) library for generating emoji-rich responses to user instructions. The workflow is designed for both Google Colab and local environments, and uses a custom dataset with instruction, response, and emoji_response fields.

## Project Structure

- `train.ipynb` — Main notebook for data preparation, model loading, fine-tuning, and testing.
- `dataset.jsonl` — Custom dataset in JSONL format, with each line containing an instruction, a text response, and an emoji-rich response.

## Workflow Overview

1. **Prepare Dataset**: Save your custom dataset as `dataset.jsonl`, where each line is a JSON object with `instruction`, `response`, and `emoji_response` fields.
2. **Install Dependencies**: The notebook installs all required libraries, handling both Colab and local environments.
3. **Load Model**: Loads the Qwen3-4B-Instruct model using Unsloth, and configures it for LoRA fine-tuning.
4. **Format Dataset**: Loads and formats the dataset using a chat template suitable for Qwen3.
5. **Configure Trainer**: Sets up the trainer with checkpointing and masks instructions so the model learns only from the `emoji_response`.
6. **Train Model**: Fine-tunes the model, displaying GPU memory stats and training progress.
7. **Test Model**: Generates emoji responses for sample instructions to validate the fine-tuned model.
8. **Save Model**: Saves the final LoRA adapters and tokenizer for future use or sharing.

## Example Dataset Entry
```json
{"instruction": "What is the capital of India?", "response": "The capital of India is New Delhi.", "emoji_response": "🇮🇳 Capital is New Delhi! 🏙️"}
```

## Requirements
- Python 3.8+
- GPU with sufficient memory (recommended for training)
- [Unsloth](https://github.com/unslothai/unsloth)
- [Transformers](https://github.com/huggingface/transformers)
- [TRL](https://github.com/huggingface/trl)
- [Datasets](https://github.com/huggingface/datasets)

All dependencies are installed automatically in the notebook.

## Usage
1. Open `train.ipynb` in your preferred environment (Colab or local Jupyter).
2. Run each cell in order. The notebook will:
   - Prepare the dataset
   - Install dependencies
   - Load and configure the model
   - Format the dataset
   - Set up and run training
   - Test and save the model

## Customization
- **Dataset**: Add your own instructions and emoji responses to `dataset.jsonl`.
- **Model**: Change the base model or LoRA parameters in the notebook as needed.
- **Training Steps**: Adjust `max_steps` and other training parameters for longer or more robust training.

## Output
- The fine-tuned LoRA adapters and tokenizer are saved in the `lora_model` directory.
- Optionally, you can push your model to the Hugging Face Hub.

## License
This project is for educational and research purposes. Please check the licenses of the base model and libraries used.

---
Inspired by the Unsloth project and the Hugging Face ecosystem.
