# EmoGPTji Data Processing Pipeline

This repository contains scripts and utilities for generating, processing, and analyzing emoji-style responses using LLMs (Large Language Models). The workflow is designed to convert standard text responses into concise, emoji-rich answers, and to visualize and prepare the data for further use (e.g., fine-tuning or benchmarking).

---

## Table of Contents

- Project Overview
- Directory Structure
- Setup Instructions
- Environment Variables
- Usage Guide
  - 1. Parsing and Generating Emoji Responses
  - 2. Data Conversion for Qwen Format
  - 3. Token Analysis and Visualization
- File Descriptions
- Notes
- License

---

## Project Overview

The pipeline automates the following tasks:
- **Parsing**: Reads a dataset of instructions and responses, generates emoji-style responses using LLMs via the Groq API, and saves the results.
- **Conversion**: Converts the processed data into a format suitable for Qwen or similar models.
- **Visualization**: Analyzes and plots token usage statistics for normal vs. emoji responses.

---

## Directory Structure

```
.env
.gitignore
convert.py
dataset.jsonl
output.jsonl
parser-logs.csv
parser.py
plot.py
progress.txt
requirements.txt
standard.json
standard.jsonl
graphs/
    token_comparison_all.png
    token_comparison_first_10.png
    ...
```

- **[`dataset.jsonl`](dataset.jsonl )**: Input dataset (instructions and responses).
- **[`output.jsonl`](output.jsonl )**: Output with emoji responses.
- **[`standard.jsonl`](standard.jsonl )**: Converted dataset in Qwen format.
- **graphs/**: Output directory for generated plots.

---

## Setup Instructions

1. **Clone the repository** and navigate to the project directory.

2. **Install Python dependencies**:
    ```sh
    pip install -r requirements.txt
    ```
    Additional dependency for token counting:
    ```sh
    pip install tiktoken
    ```

3. **Set up your environment variables**:
    - Copy `.env.example` to [`.env`](.env ) (if provided), or create a [`.env`](.env ) file.
    - Add your Groq API key:
      ```
      GROQ_API_KEY=your_groq_api_key_here
      ```

---

## Environment Variables

- `GROQ_API_KEY`: Your API key for the Groq LLM service.

---

## Usage Guide

### 1. Parsing and Generating Emoji Responses

**Input:** `dataset.jsonl`  
**Output:** `output.jsonl`

Run the parser to generate emoji-style responses:
```sh
python parser.py
```
- The script will resume from the last processed line (tracked in `progress.txt`).
- It uses the Groq API to generate emoji responses.
- Handles rate limits and allows manual/automatic batching.

---

### 2. Data Conversion for Qwen Format

**Input:** `output.jsonl`  
**Output:** `standard.jsonl`

Convert the processed data to Qwen-compatible format:
```sh
python convert.py
```
- Produces a JSON array alternating between `"from": "human"` and `"from": "gpt"` messages.

---

### 3. Token Analysis and Visualization

**Input:** `output.jsonl`  
**Output:** Plots in `graphs/`

Generate token usage plots:
```sh
python plot.py
```
- Compares token counts between normal and emoji responses.
- Saves bar plots in the `graphs/` directory.

---

## File Descriptions

- `parser.py`: Main script for generating emoji responses using LLMs.
- `convert.py`: Converts output to Qwen format.
- `plot.py`: Analyzes and visualizes token usage.
- `requirements.txt`: Python dependencies.
- `output.jsonl`: Emoji-augmented dataset (generated).
- `standard.jsonl`: Qwen-formatted dataset (generated).
- `progress.txt`: Tracks progress for resuming parsing.
- `graphs/`: Output directory for plots.

---

## License

This project is for research and educational purposes. See [LICENSE](LICENSE) for details (if provided).

---

**Contact:**  
For questions or issues, please open an issue in the repository or contact the maintainer.

---

**Happy Emojifying!** 🚀
