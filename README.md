# ai-generated-media-provenance-card-maker-20260703

Create shareable provenance cards for AI-generated images, video, and audio assets.

## Pain point
AI agents and fast-moving developer workflows create artifacts that are hard to audit with ordinary scripts. This tool focuses on one small, repeatable check that can run locally and in CI.

## Why now
Current open-source discussion is dominated by AI coding agents, MCP tool surfaces, CLI-first workflows, cost control, security, and provenance. Teams need tiny utilities that produce evidence without sending private data to a hosted service.

## Install and run
Requires Python 3.9+ and no third-party packages.

```bash
python ai_generated_media_provenance_card_maker.py --help
python ai_generated_media_provenance_card_maker.py examples/media-manifest.json --out examples/provenance.md
```

## Example
Input lives in `examples/media-manifest.json`.

```bash
python ai_generated_media_provenance_card_maker.py examples/media-manifest.json --out examples/provenance.md
```

## Roadmap
- Add GitHub Action examples.
- Add richer machine-readable output.
- Add more real-world fixtures from community feedback.

## License
MIT
