"""LLM provider integrations for Ollama and LMStudio."""

from abc import ABC, abstractmethod
from typing import Optional
import ollama
from openai import OpenAI
from config import LLMConfig, OLLAMA_BASE_URL, LMSTUDIO_BASE_URL


class LLMProvider(ABC):
    """Base class for LLM providers."""
    
    def __init__(self, config: LLMConfig):
        self.config = config
    
    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate text using the LLM."""
        pass


class OllamaProvider(LLMProvider):
    """Ollama LLM provider."""
    
    def __init__(self, config: LLMConfig):
        super().__init__(config)
        self.base_url = config.base_url or OLLAMA_BASE_URL
        self.client = ollama.Client(host=self.base_url)
    
    def generate(self, prompt: str) -> str:
        """Generate text using Ollama."""
        try:
            response = self.client.generate(
                model=self.config.model,
                prompt=prompt,
                options={
                    'temperature': self.config.temperature,
                    'num_predict': self.config.max_tokens,
                }
            )
            return response['response']
        except Exception as e:
            raise Exception(f"Ollama generation failed: {str(e)}")


class LMStudioProvider(LLMProvider):
    """LMStudio LLM provider (OpenAI-compatible API)."""
    
    def __init__(self, config: LLMConfig):
        super().__init__(config)
        self.base_url = config.base_url or LMSTUDIO_BASE_URL
        self.client = OpenAI(
            base_url=self.base_url,
            api_key="lm-studio"  # LMStudio doesn't require a real API key
        )
    
    def generate(self, prompt: str) -> str:
        """Generate text using LMStudio."""
        try:
            response = self.client.chat.completions.create(
                model=self.config.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"LMStudio generation failed: {str(e)}")


def get_provider(config: LLMConfig) -> LLMProvider:
    """Factory function to get the appropriate LLM provider."""
    providers = {
        'ollama': OllamaProvider,
        'lmstudio': LMStudioProvider,
    }
    
    provider_class = providers.get(config.provider.lower())
    if not provider_class:
        raise ValueError(f"Unknown provider: {config.provider}. Supported: {list(providers.keys())}")
    
    return provider_class(config)
