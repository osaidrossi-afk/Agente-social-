# Agente social brandizzato

Questo repository contiene un esempio di agente che si collega a più canali social e pubblica post già "brandizzati" seguendo linee guida coerenti. L'obiettivo è avere un unico entry-point che prenda un piano editoriale, applichi tono di voce, CTA e hashtag del brand e infine invii i contenuti ai canali desiderati.

## Requisiti

- Python 3.11+
- opzionale: `pytest` se vuoi eseguire i test automatizzati

## Installazione rapida

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> Il file `requirements.txt` include solo `pytest` per i test. Il codice dell'agente utilizza esclusivamente la libreria standard di Python.

## Struttura del progetto

- `social_agent/`: package principale con brand profile, orchestratore e client
- `examples/`: file JSON di esempio per configurazione e piano editoriale
- `logs/`: cartella che conterrà i post pubblicati dal client `mock`
- `tests/`: test automatizzati di base

## Creare la configurazione del brand

Parti da `examples/config.example.json` e personalizza:

```json
{
  "brand": {
    "name": "Atelier Digitale",
    "tone": "tono positivo, concreto e vicino al cliente",
    "hashtags": ["#AtelierDigitale", "#CresciConNoi"],
    "call_to_action": "Prenota una call gratuita su atelierdigitale.example/book"
  },
  "channels": [
    {"name": "LinkedIn", "type": "mock", "config": {"log_dir": "logs"}},
    {"name": "Instagram", "type": "mock", "config": {"log_dir": "logs"}}
  ]
}
```

Per canali reali puoi implementare nuovi client partendo da `social_agent/clients/base.py` e aggiungerli al dizionario `CLIENTS`.

## Definire il piano editoriale

Ogni elemento contiene titolo, testo, hashtag extra e media opzionali. Vedi `examples/content_plan.example.json`.

```json
[
  {
    "title": "Lancia il tuo e-commerce in 30 giorni",
    "body": "Abbiamo progettato un percorso guidato...",
    "hashtags": ["#ecommerce", "#digitalmarketing"],
    "media": ["images/mockup-shop.png"]
  }
]
```

## Esecuzione

```bash
python -m social_agent --config examples/config.example.json --content examples/content_plan.example.json --dry-run
```

- Con `--dry-run` l'agente mostra a video i post con il branding applicato.
- Senza `--dry-run` ogni post viene pubblicato su tutti i canali configurati. Il client `mock` salva le pubblicazioni nella cartella `logs/` (un file per canale) e restituisce un identificativo di consegna.

## Estensioni possibili

- aggiungere un planner che generi i contenuti partendo da template o API esterne
- integrare API reali (Facebook, LinkedIn, Instagram, ecc.) implementando nuovi `ChannelClient`
- collegare un sistema di monitoraggio (es. webhook) che avvisi quando una pubblicazione fallisce

## Test

```bash
pytest
```
