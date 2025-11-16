"""Interfaccia a riga di comando per l'agente social."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .agent import SocialAgent, load_content


def main() -> None:
    parser = argparse.ArgumentParser(description="Esegue il piano editoriale brandizzato")
    parser.add_argument("--config", required=True, help="Percorso del file di configurazione JSON")
    parser.add_argument(
        "--content",
        required=True,
        help="File JSON con il piano editoriale da pubblicare",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Mostra sullo schermo i post invece di pubblicarli",
    )
    args = parser.parse_args()

    agent = SocialAgent.from_file(args.config)
    content_items = load_content(args.content)

    if args.dry_run:
        for piece in content_items:
            print("=" * 20)
            print(piece.title)
            print(agent.brand.apply_to(piece.render(), piece.hashtags))
        return

    results = agent.publish_content(content_items)
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
