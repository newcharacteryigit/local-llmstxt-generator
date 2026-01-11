# llms.txt Generator

A Python terminal application that crawls websites and generates `llms.txt` files using local LLMs (Ollama or LMStudio).

## Features

-**Full Site Crawling** - Crawls entire websites using crawl4ai
-**Local LLM Support** - Works with Ollama and LMStudio

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure you have either **Ollama** or **LMStudio** running locally:
   - **Ollama**: Install from [ollama.ai](https://ollama.ai) and run `ollama serve`
   - **LMStudio**: Download from [lmstudio.ai](https://lmstudio.ai) and start the local server

## Usage

### Basic Usage

```bash
# Using Ollama
python main.py https://example.com --provider ollama --model llama2

# Using LMStudio
python main.py https://example.com --provider lmstudio --model my-model
```

### Advanced Options

```bash
python main.py <URL> [OPTIONS]

Options:
  -p, --provider [ollama|lmstudio]  LLM provider to use (required)
  -m, --model TEXT                  Model name (required)
  -o, --output TEXT                 Output file path (default: llms.txt)
  --max-pages INTEGER               Maximum pages to crawl (default: 100)
  --base-url TEXT                   Custom LLM API base URL
  --temperature FLOAT               LLM temperature (default: 0.7)
  --help                            Show this message and exit
```

### Examples

```bash
# Basic Ollama usage
python main.py https://docs.python.org -p ollama -m llama2

# Custom output file
python main.py https://example.com -p ollama -m mistral -o my-docs.txt

# Crawl more pages
python main.py https://example.com -p lmstudio -m gpt-4 --max-pages 200

# Custom LMStudio endpoint
python main.py https://example.com -p lmstudio -m my-model --base-url http://localhost:8080/v1
```

## How It Works

1. **Crawl**: Uses crawl4ai to recursively crawl the entire website
2. **Extract**: Extracts and combines content from all pages
3. **Generate**: Sends content to your local LLM to create a structured llms.txt
4. **Save**: Saves the generated content to a file

## Configuration

Default settings are in `config.py`:
- Max pages: 100 (safety limit)
- Temperature: 0.7
- Max tokens: 4000
- Crawl depth: Unlimited (full site)

## Output Format

The generated llms.txt file includes:
- Website overview and summary
- Key sections with descriptions
- Important links and resources
- Technical documentation
- API and usage information

## Requirements

- Python 3.8+
- Ollama or LMStudio running locally
