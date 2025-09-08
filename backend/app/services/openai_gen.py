from ..core.config import get_settings
from typing import Optional


settings = get_settings()


def generate_article_markdown(topic_title: str, word_count: int | None, tone: Optional[str], audience: Optional[str]) -> str:
    # Offline fallback template when OpenAI key missing. Replace with real OpenAI API later.
    desired_words = word_count or 1200
    tone_text = tone or "informative"
    audience_text = audience or "general readers"
    return f"""
# {topic_title}

> Tone: {tone_text} | Audience: {audience_text} | Target length: ~{desired_words} words

## Introduction
Provide context about the topic and why it matters to readers in Dubai. [Editor Note: verify latest market data]

## Key Points
1. Definition and overview
2. Benefits and considerations
3. Typical process and timelines
4. Costs, fees, and budgeting tips [Editor Note: verify legal details]
5. Common mistakes to avoid

## Frequently Asked Questions
- What is the eligibility?
- How long does it take?
- What documents are required?

## Step-by-Step Guide
Break down the process with actionable steps.

## SEO Entities and Related Terms
List related keywords and entities to improve topical coverage.

## Conclusion
Summarize actionable advice and include a clear call-to-action.
""".strip()


