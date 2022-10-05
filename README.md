# SoloSpark Project Generator

SoloSpark is a solo experiment in mimicking a genuine product journey. It randomly combines genres, audiences, and tooling to suggest hands-on solo project ideas that feel like something a developer could actually build.

## Why SoloSpark?
- Reinforces the feeling of working through a personal backlog item.
- Keeps creativity flowing when you want to sketch prototypes without committing to a roadmap.
- Can seed blog posts, prototypes, or hobby launches that span web2, web3, AI, bot, and tooling spaces.

## What's inside
- `src/solo_spark.py` – CLI entry point that produces a narrative-style project idea.
- `data/components.json` – curated idea ingredients (audiences, industries, and differentiators).
- `tests/test_generator.py` – lightweight assertions around idea structure and randomness fallbacks.
- `.gitignore` – tailored ignores for Python and editor noise.

## Workflow
1. Review the data and optionally add your own components.
2. Run `python src/solo_spark.py --idea` to receive a fresh project prompt.
3. Pick the pieces you like and pursue the sprint, committing little by little just like a real solo contributor.

## CLI quick-start
Use `scripts/run_idea.sh` to replay a two-idea burst that sounds like the kind of weekend synapse firing a solo founder would actually ship. The script keeps the prompts in `story` mode so the output feels like a build log, and can be rerun any time you need a fresh idea mix.

## Next steps
- Expand into a lightweight web UI.
- Add star ratings and persist idea sketches to Markdown files.
