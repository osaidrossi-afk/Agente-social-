"""Modelli per definire i contenuti social."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, List


@dataclass
class ContentPiece:
    """Elemento di piano editoriale."""

    title: str
    body: str
    hashtags: List[str] = field(default_factory=list)
    media: List[str] | None = None

    def render(self) -> str:
        """Ritorna il testo pronto per il branding."""

        parts: List[str] = [self.title.strip(), "", self.body.strip()]
        return "\n".join(part for part in parts if part)

    @classmethod
    def from_dict(cls, payload: dict) -> "ContentPiece":
        return cls(
            title=payload.get("title", ""),
            body=payload.get("body", ""),
            hashtags=list(payload.get("hashtags", [])),
            media=list(payload.get("media", []) or []),
        )

    @staticmethod
    def load_many(items: Iterable[dict]) -> List["ContentPiece"]:
        return [ContentPiece.from_dict(item) for item in items]
