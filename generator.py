"""llms.txt file generator."""

from pathlib import Path
from config import LLMS_TXT_PROMPT
from llm_providers import LLMProvider
from rich.console import Console

console = Console()


class LLMSTxtGenerator:
    """Generate llms.txt files using LLM."""
    
    def __init__(self, llm_provider: LLMProvider):
        self.llm = llm_provider
    
    def generate(self, url: str, content: str) -> str:
        """Generate llms.txt content from website content."""
        console.print("\n[bold blue]Generating llms.txt with LLM...[/bold blue]")
        
        # Create prompt
        prompt = LLMS_TXT_PROMPT.format(url=url, content=content)
        
        # Generate using LLM
        try:
            result = self.llm.generate(prompt)
            console.print("[bold green]✓ Generation complete![/bold green]\n")
            return result
        except Exception as e:
            console.print(f"[bold red]✗ Generation failed: {str(e)}[/bold red]")
            raise
    
    def save_to_file(self, content: str, output_path: str = "llms.txt") -> None:
        """Save generated content to file."""
        try:
            Path(output_path).write_text(content, encoding='utf-8')
            console.print(f"[bold green]✓ Saved to {output_path}[/bold green]")
        except Exception as e:
            console.print(f"[bold red]✗ Failed to save file: {str(e)}[/bold red]")
            raise
