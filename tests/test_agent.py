import json

from social_agent.agent import ChannelConfig, SocialAgent
from social_agent.brand import BrandProfile
from social_agent.content import ContentPiece


def test_agent_publishes_to_all_channels(tmp_path):
    logs_dir = tmp_path / "logs"
    brand = BrandProfile(name="Brand", tone="energico", hashtags=["#brand"])
    channels = [
        ChannelConfig(name="LinkedIn", type="mock", config={"log_dir": str(logs_dir)}),
        ChannelConfig(name="Instagram", type="mock", config={"log_dir": str(logs_dir)}),
    ]
    agent = SocialAgent(brand=brand, channels=channels)

    content = [ContentPiece(title="Titolo", body="Corpo", hashtags=["#extra"])]
    results = agent.publish_content(content)

    assert len(results) == 2
    # Controlla che i file siano stati generati
    for channel in ("linkedin", "instagram"):
        log_file = logs_dir / f"{channel}.log"
        assert log_file.exists()
        entries = [json.loads(line) for line in log_file.read_text(encoding="utf-8").splitlines()]
        assert entries[0]["channel"].lower() == channel
        assert "#brand" in entries[0]["body"]
