from social_agent.brand import BrandProfile


def test_apply_to_adds_branding_and_hashtags():
    brand = BrandProfile(name="Test", tone="amichevole", hashtags=["#brand"], call_to_action="Visita il sito")
    result = brand.apply_to("Ciao mondo", ["#ciao", "#brand"])

    assert "Ciao mondo" in result
    assert "Voce del brand" in result
    assert result.count("#brand") == 1  # niente duplicati
    assert "Visita il sito" in result
