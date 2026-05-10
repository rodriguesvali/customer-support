from __future__ import annotations

import re
from pathlib import Path
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class MarkdownSearchInput(BaseModel):
    query: str = Field(description="Customer issue summary or search terms.")
    issue_category: str | None = Field(default=None, description="Optional issue category.")
    max_results: int = Field(default=3, ge=1, le=10)


class MarkdownKnowledgeBaseSearchTool(BaseTool):
    name: str = "search_approved_markdown_knowledge_base"
    description: str = (
        "Search approved local Markdown support documentation. Returns compact source "
        "references and excerpts. Use this before making documentation-backed claims."
    )
    args_schema: Type[BaseModel] = MarkdownSearchInput
    knowledge_base_path: Path

    def _run(self, query: str, issue_category: str | None = None, max_results: int = 3) -> str:
        documents = list(self._iter_documents())
        if not documents:
            return "No approved Markdown knowledge base files were found."

        terms = self._terms(" ".join(part for part in [query, issue_category or ""] if part))
        if not terms:
            return "No searchable terms were provided."

        ranked = sorted(
            (
                (self._score(text, terms), title, path, text)
                for title, path, text in documents
            ),
            key=lambda item: item[0],
            reverse=True,
        )

        matches = [item for item in ranked if item[0] > 0][:max_results]
        if not matches:
            return "No matching approved documentation was found."

        lines: list[str] = []
        for score, title, path, text in matches:
            excerpt = self._excerpt(text, terms)
            lines.append(
                f"Title: {title}\nReference: {path}\nRelevance: {score}\nExcerpt: {excerpt}"
            )
        return "\n\n".join(lines)

    def _iter_documents(self) -> list[tuple[str, str, str]]:
        root = self.knowledge_base_path
        if not root.exists():
            return []

        documents: list[tuple[str, str, str]] = []
        for path in sorted(root.rglob("*.md")):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            title = self._title_for(path, text)
            reference = str(path.relative_to(root))
            documents.append((title, reference, text))
        return documents

    @staticmethod
    def _title_for(path: Path, text: str) -> str:
        for line in text.splitlines():
            if line.startswith("# "):
                return line.removeprefix("# ").strip()
        return path.stem.replace("-", " ").title()

    @staticmethod
    def _terms(value: str) -> set[str]:
        ignored = {"a", "an", "and", "for", "in", "is", "of", "or", "the", "to", "with"}
        return {
            term
            for term in re.findall(r"[a-z0-9]{3,}", value.lower())
            if term not in ignored
        }

    @staticmethod
    def _score(text: str, terms: set[str]) -> int:
        normalized = text.lower()
        return sum(normalized.count(term) for term in terms)

    @staticmethod
    def _excerpt(text: str, terms: set[str], max_chars: int = 420) -> str:
        compact = re.sub(r"\s+", " ", text).strip()
        lower = compact.lower()
        first_match = min((lower.find(term) for term in terms if term in lower), default=0)
        start = max(first_match - 80, 0)
        excerpt = compact[start : start + max_chars]
        return excerpt.strip()

