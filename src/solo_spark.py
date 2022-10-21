"""SoloSpark CLI for generating solo project prompts."""

import argparse
import json
import random
from pathlib import Path
from typing import Dict

ROOT = Path(__file__).resolve().parent.parent
COMPONENTS_FILE = ROOT / "data" / "components.json"


def load_components(path: Path) -> Dict[str, list]:
    """Load the seed components that shape each idea."""
    if not path.exists():
        raise FileNotFoundError(f"Missing components file at {path}")
    with path.open() as stream:
        data = json.load(stream)
    return data


def build_idea(components: Dict[str, list]) -> str:
    """Assemble a single idea from each component bank."""
    try:
        audience = random.choice(components["audiences"])
        industry = random.choice(components["industries"])
        tech = random.choice(components["tech_styles"])
        differentiator = random.choice(components["differentiators"])
    except KeyError as exc:
        raise RuntimeError("Component bank imbalance") from exc

    idea = (
        f"Blend {industry} with {tech} for {audience}, "
        f"and keep it grounded by shipping {differentiator}."
    )
    return idea


def format_output(idea: str, mode: str) -> str:
    """Apply different framing styles for the idea text."""
    if mode == "lean":
        return idea
    mode_map = {
        "story": f"Storytime: {idea} This feels like a weekend sprint with tangible beta vibes.",
        "plan": f"Plan outline:\n1. Define a MVP around {idea}\n2. Sketch edges and scope\n3. Ship first draft."
    }
    return mode_map.get(mode, idea)


def describe_components(components: Dict[str, list]) -> str:
    """Return a little summary of the seed pools (used when verbose)."""
    return " | ".join(
        f"{key}:{len(value)}" for key, value in components.items()
    )


def parse_args():
    parser = argparse.ArgumentParser(description="Generate a solo project idea with SoloSpark.")
    parser.add_argument("--idea", action="store_true", help="Print a fresh idea")
    parser.add_argument("--verbose", action="store_true", help="Dump the raw components used")
    parser.add_argument("--mode", choices=["lean", "story", "plan"], default="story")
    parser.add_argument("--seed", type=int, help="Lock randomness for reproducible prompts")
    parser.add_argument("--count", type=int, default=1, help="How many ideas to emit")
    return parser.parse_args()


def main():
    args = parse_args()
    if args.seed is not None:
        random.seed(args.seed)

    components = load_components(COMPONENTS_FILE)

    for index in range(args.count):
        idea = build_idea(components)
        output = format_output(idea, args.mode)
        print(f"Idea {index + 1}: {output}\n")
        if args.verbose:
            print("Raw ingredients:")
            print(describe_components(components))
            print(json.dumps(components, indent=2))


if __name__ == "__main__":
    main()
