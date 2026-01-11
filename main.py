"""llms.txt Generator - Terminal Application

A tool to crawl websites and generate llms.txt files using local LLMs.
"""

import asyncio
import click
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

from config import LLMConfig, CrawlConfig
from crawler import crawl_website
from generator import LLMSTxtGenerator
from llm_providers import get_provider

console = Console()


def print_banner():
    """Print application banner."""
    banner = """
    ╔═══════════════════════════════════════╗
    ║     llms.txt Generator v1.0           ║
    ║  Crawl websites & generate llms.txt   ║
    ╚═══════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold blue"))


@click.command()
@click.argument('url')
@click.option('--provider', '-p', 
              type=click.Choice(['ollama', 'lmstudio'], case_sensitive=False),
              required=True,
              help='LLM provider to use')
@click.option('--model', '-m',
              required=True,
              help='Model name (e.g., llama2, mistral, etc.)')
@click.option('--output', '-o',
              default='llms.txt',
              help='Output file path (default: llms.txt)')
@click.option('--max-pages',
              default=100,
              help='Maximum number of pages to crawl (default: 100)')
@click.option('--base-url',
              default=None,
              help='Custom LLM API base URL')
@click.option('--temperature',
              default=0.7,
              type=float,
              help='LLM temperature (default: 0.7)')
def main(url: str, provider: str, model: str, output: str, max_pages: int, base_url: str, temperature: float):
    """
    Generate llms.txt file by crawling a website.
    
    Examples:
    
        # Using Ollama with llama2:
        python main.py https://example.com --provider ollama --model llama2
        
        # Using LMStudio with custom model:
        python main.py https://example.com --provider lmstudio --model my-model
        
        # Custom output file:
        python main.py https://example.com -p ollama -m mistral -o output.txt
    """
    print_banner()
    
    try:
        # Configure LLM
        llm_config = LLMConfig(
            provider=provider,
            model=model,
            base_url=base_url,
            temperature=temperature
        )
        
        # Configure crawler
        crawl_config = CrawlConfig(
            max_depth=-1,  # Unlimited (full site)
            max_pages=max_pages
        )
        
        console.print(f"[bold]Configuration:[/bold]")
        console.print(f"  • Provider: [cyan]{provider}[/cyan]")
        console.print(f"  • Model: [cyan]{model}[/cyan]")
        console.print(f"  • URL: [cyan]{url}[/cyan]")
        console.print(f"  • Output: [cyan]{output}[/cyan]")
        console.print(f"  • Max pages: [cyan]{max_pages}[/cyan]")
        console.print()
        
        # Step 1: Crawl website
        content = asyncio.run(crawl_website(url, crawl_config))
        
        if not content:
            console.print("[bold red]No content extracted from website![/bold red]")
            return
        
        # Step 2: Initialize LLM provider
        console.print(f"[bold blue]Initializing {provider} provider...[/bold blue]")
        llm_provider = get_provider(llm_config)
        console.print("[bold green]✓ Provider initialized[/bold green]\n")
        
        # Step 3: Generate llms.txt
        generator = LLMSTxtGenerator(llm_provider)
        llms_txt_content = generator.generate(url, content)
        
        # Step 4: Save to file
        generator.save_to_file(llms_txt_content, output)
        
        # Success message
        console.print()
        console.print(Panel(
            f"[bold green]✓ Successfully generated llms.txt![/bold green]\n"
            f"File saved to: [cyan]{output}[/cyan]",
            style="green"
        ))
        
    except KeyboardInterrupt:
        console.print("\n[yellow]Operation cancelled by user[/yellow]")
    except Exception as e:
        console.print(f"\n[bold red]Error: {str(e)}[/bold red]")
        raise


if __name__ == '__main__':
    main()
