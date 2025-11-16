"""Definisce le regole di branding per i contenuti pubblicati."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, List


@dataclass
class BrandProfile:
    """Linee guida per la voce del marchio."""

    name: str
    tone: str
    hashtags: List[str] = field(default_factory=list)
    call_to_action: str | None = None

    def apply_to(self, text: str, extra_tags: Iterable[str] | None = None) -> str:
        """Applica voce e hashtag al testo fornito."""

        normalized = text.strip()
        if not normalized:
            raise ValueError("Il testo del post non può essere vuoto")

        fragments: List[str] = [normalized]
        fragments.append(f"Voce del brand ({self.name}): {self.tone}.")
        if self.call_to_action:
            fragments.append(self.call_to_action.strip())

        tags = list(dict.fromkeys([*(extra_tags or []), *self.hashtags]))
        if tags:
            fragments.append(" ".join(tags))

        return "\n\n".join(fragments)
