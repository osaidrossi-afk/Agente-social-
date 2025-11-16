"""Coordinatore principale dell'agente social."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

from .brand import BrandProfile
from .clients.base import BaseChannelClient, build_client
from .content import ContentPiece


@dataclass
class ChannelConfig:
    name: str
    type: str
    config: dict


class SocialAgent:
    """Carica i contenuti e li pubblica rispettando le linee guida brand."""

    def __init__(self, brand: BrandProfile, channels: Iterable[ChannelConfig]):
        self.brand = brand
        self.channels: List[BaseChannelClient] = [
            build_client(channel.name, channel.type, channel.config) for channel in channels
        ]

    @classmethod
    def from_file(cls, config_path: str | Path) -> "SocialAgent":
        payload = json.loads(Path(config_path).read_text(encoding="utf-8"))
        brand = BrandProfile(
            name=payload["brand"]["name"],
            tone=payload["brand"].get("tone", ""),
            hashtags=payload["brand"].get("hashtags", []),
            call_to_action=payload["brand"].get("call_to_action"),
        )
        channels = [
            ChannelConfig(
                name=item["name"],
                type=item.get("type", "mock"),
                config=item.get("config", {}),
            )
            for item in payload.get("channels", [])
        ]
        return cls(brand=brand, channels=channels)

    def publish_content(self, content: Iterable[ContentPiece]) -> List[dict]:
        """Pubblica tutti i contenuti su ogni canale e ritorna i risultati."""

        results: List[dict] = []
        for piece in content:
            body = self.brand.apply_to(piece.render(), piece.hashtags)
            payload = {
                "title": piece.title,
                "body": body,
                "media": piece.media or [],
            }
            for client in self.channels:
                message_id = client.publish(payload)
                results.append({
                    "channel": client.name,
                    "title": piece.title,
                    "message_id": message_id,
                })
        return results


def load_content(path: str | Path) -> List[ContentPiece]:
    raw_items = json.loads(Path(path).read_text(encoding="utf-8"))
    return ContentPiece.load_many(raw_items)
