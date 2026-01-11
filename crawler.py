"""Website crawler using crawl4ai."""

import asyncio
from typing import List, Dict, Set
from urllib.parse import urljoin, urlparse
from crawl4ai import AsyncWebCrawler
from crawl4ai.extraction_strategy import LLMExtractionStrategy
from config import CrawlConfig
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()


class WebsiteCrawler:
    """Crawl website and extract content."""
    
    def __init__(self, config: CrawlConfig):
        self.config = config
        self.visited_urls: Set[str] = set()
        self.pages: List[Dict[str, str]] = []
    
    def _is_same_domain(self, url: str, base_url: str) -> bool:
        """Check if URL belongs to the same domain."""
        return urlparse(url).netloc == urlparse(base_url).netloc
    
    async def _crawl_page(self, crawler: AsyncWebCrawler, url: str, base_url: str, depth: int = 0) -> None:
        """Recursively crawl a page and its links."""
        # Check limits
        if url in self.visited_urls:
            return
        
        if len(self.visited_urls) >= self.config.max_pages:
            console.print(f"[yellow]Reached max pages limit ({self.config.max_pages})[/yellow]")
            return
        
        if self.config.max_depth != -1 and depth > self.config.max_depth:
            return
        
        # Mark as visited
        self.visited_urls.add(url)
        
        try:
            # Crawl the page
            result = await crawler.arun(
                url=url,
                word_count_threshold=10,
                bypass_cache=True,
            )
            
            if result.success:
                # Extract content
                page_data = {
                    'url': url,
                    'title': result.metadata.get('title', 'No title'),
                    'content': result.markdown[:10000] if result.markdown else result.cleaned_html[:10000],  # Limit content size
                    'links': result.links.get('internal', []) if hasattr(result, 'links') and result.links else []
                }
                self.pages.append(page_data)
                console.print(f"[green]✓[/green] Crawled: {url} (depth: {depth})")
                
                # Extract and crawl links (full site crawl)
                if result.links and 'internal' in result.links:
                    for link_data in result.links['internal'][:10]:  # Limit links per page to avoid explosion
                        link = link_data.get('href', '') if isinstance(link_data, dict) else link_data
                        if link:
                            absolute_url = urljoin(url, link)
                            if self._is_same_domain(absolute_url, base_url) and absolute_url not in self.visited_urls:
                                await self._crawl_page(crawler, absolute_url, base_url, depth + 1)
            else:
                console.print(f"[red]✗[/red] Failed to crawl: {url}")
                
        except Exception as e:
            console.print(f"[red]Error crawling {url}: {str(e)}[/red]")
    
    async def crawl(self, url: str) -> List[Dict[str, str]]:
        """Crawl the entire website starting from the given URL."""
        console.print(f"\n[bold blue]Starting full site crawl:[/bold blue] {url}")
        console.print(f"[dim]Max pages: {self.config.max_pages}[/dim]\n")
        
        async with AsyncWebCrawler(verbose=False) as crawler:
            await self._crawl_page(crawler, url, url, depth=0)
        
        console.print(f"\n[bold green]Crawling complete![/bold green]")
        console.print(f"Total pages crawled: {len(self.pages)}\n")
        
        return self.pages
    
    def get_combined_content(self) -> str:
        """Combine all crawled content into a single string."""
        combined = []
        for page in self.pages:
            combined.append(f"# {page['title']}\nURL: {page['url']}\n\n{page['content']}\n\n{'='*80}\n\n")
        return '\n'.join(combined)


async def crawl_website(url: str, config: CrawlConfig) -> str:
    """Crawl website and return combined content."""
    crawler = WebsiteCrawler(config)
    await crawler.crawl(url)
    return crawler.get_combined_content()
