"""Client per pubblicare contenuti sui canali social."""

from __future__ import annotations

import json
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path
from typing import Dict, Type


class BaseChannelClient(ABC):
    """Interfaccia minimale per un client social."""

    type_name: str

    def __init__(self, name: str, config: dict | None = None) -> None:
        self.name = name
        self.config = config or {}

    @abstractmethod
    def publish(self, payload: dict) -> str:
        """Pubblica un payload e ritorna un identificativo."""


class MockChannelClient(BaseChannelClient):
    """Client che salva i post su file, utile per test e demo."""

    type_name = "mock"

    def __init__(self, name: str, config: dict | None = None) -> None:
        super().__init__(name, config)
        log_dir = Path(self.config.get("log_dir", "logs"))
        log_dir.mkdir(parents=True, exist_ok=True)
        self.log_file = log_dir / f"{self.name.lower().replace(' ', '_')}.log"

    def publish(self, payload: dict) -> str:
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "channel": self.name,
            **payload,
        }
        with self.log_file.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return f"mock://{self.name}/{entry['timestamp']}"


CLIENTS: Dict[str, Type[BaseChannelClient]] = {
    MockChannelClient.type_name: MockChannelClient,
}


def build_client(name: str, type_name: str, config: dict | None = None) -> BaseChannelClient:
    try:
        client_cls = CLIENTS[type_name]
    except KeyError as exc:
        raise ValueError(f"Tipo di client sconosciuto: {type_name}") from exc
    return client_cls(name, config)
