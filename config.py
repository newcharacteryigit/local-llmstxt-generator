"""Configuration settings for llms.txt generator."""

from typing import Optional
from pydantic import BaseModel


class LLMConfig(BaseModel):
    """LLM provider configuration."""
    provider: str  # 'ollama' or 'lmstudio'
    model: str
    base_url: Optional[str] = None
    temperature: float = 0.7
    max_tokens: int = 4000


class CrawlConfig(BaseModel):
    """Web crawling configuration."""
    max_depth: int = -1  # -1 means unlimited (full site)
    max_pages: int = 100  # Safety limit
    timeout: int = 30
    user_agent: str = "llmstxt-generator/1.0"


# Default API endpoints
OLLAMA_BASE_URL = "http://localhost:11434"
LMSTUDIO_BASE_URL = "http://localhost:1234/v1"

# llms.txt format template
LLMS_TXT_PROMPT = """You are a documentation expert. Based on the following website content, create a well-structured llms.txt file.

The llms.txt format should include:
1. A brief overview/summary of what the website/project is about
2. Key sections with their descriptions
3. Important links and resources
4. Technical details if applicable
5. Any API or usage information

IMPORTANT: Do not use any emojis in your response. Use plain text only.

Website URL: {url}
Website Content:
{content}

Generate a comprehensive llms.txt file in markdown format that would be helpful for LLMs to understand this website. Be concise but thorough. Write in a professional tone without emojis."""
