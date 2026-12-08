"""Source categories shared by document utilities."""

from typing import Literal

SourceType = Literal[
    "peer_reviewed_paper",
    "preprint",
    "government_report",
    "government_policy",
    "research_institute_report",
    "technical_document",
    "industry_report",
    "news_article",
    "blog_post",
    "other",
]
