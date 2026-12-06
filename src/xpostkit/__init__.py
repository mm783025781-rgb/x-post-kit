"""x-post-kit: tools for writing posts that fit X's weighted 280 limit."""
from .count import fits, remaining, weighted_length
from .lint import Issue, lint

__all__ = ["Issue", "fits", "lint", "remaining", "weighted_length"]
__version__ = "0.1.0"
