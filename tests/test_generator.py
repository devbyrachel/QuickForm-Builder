"""Tests to assert that SoloSpark idea generation stays sane."""

from src.solo_spark import COMPONENTS_FILE, build_idea, format_output, load_components


def test_load_components_has_expected_sections():
    components = load_components(COMPONENTS_FILE)
    assert all(key in components for key in ["audiences", "industries", "tech_styles", "differentiators"])


def test_build_idea_returns_string():
    components = load_components(COMPONENTS_FILE)
    idea = build_idea(components)
    assert isinstance(idea, str) and idea


def test_format_output_modes():
    idea = "Blend web2 with care."
    assert "Storytime" in format_output(idea, "story")
    assert "Plan outline" in format_output(idea, "plan")
    assert format_output(idea, "lean") == idea


def test_format_output_handles_unknown_mode():
    idea = "Blend web2 with care."
    assert format_output(idea, "unknown") == idea
