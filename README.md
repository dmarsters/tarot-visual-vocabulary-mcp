# Tarot Visual Vocabulary MCP Server

Maps the complete 78-card tarot deck to a 5D aesthetic parameter space for deterministic visual vocabulary extraction and image generation prompt enhancement.

## 5D Parameter Space

| Parameter | Range | Description |
|-----------|-------|-------------|
| `symbolic_density` | 0.0–1.0 | Symbolic element count per composition |
| `arcana_weight` | 0.0–1.0 | Major (archetypal/mythic) ↔ Minor (narrative/scene) |
| `esoteric_layer` | 0.0–1.0 | Hidden symbolic overlay depth (Kabbalistic/astrological) |
| `temporal_register` | 0.0–1.0 | Art-historical period governing visual treatment |
| `chromatic_intention` | 0.0–1.0 | Color as symbolic system vs decorative |

## Architecture

- **Layer 1**: Pure taxonomy — 78 cards, 35 visual types, vocabulary catalog (0 tokens)
- **Layer 2**: Deterministic ops — decompose, trajectories, rhythmic presets, attractors (0 tokens)
- **Layer 3**: Claude synthesis — creative reinterpretation (~100-200 tokens)

## Two Entry Points

**Card-specific**: `get_card("The Tower")` → exact 5D coordinates + compositional geometry
**Intent-based**: `decompose_tarot_intent("dark mystical occult")` → keyword-matched visual types

## Deck Traditions

Supports 4 traditions that bias coordinates toward period-specific visual grammar:
- **marseille** — flat iconographic woodcut (Tarot de Marseille)
- **rider_waite_smith** — narrative illustrated scenes with elemental color
- **thoth** — geometric Kabbalistic planetary (Crowley/Harris)
- **contemporary** — abstract deconstructed modern reinterpretation

## Deployment

```bash
# FastMCP Cloud
fastmcp deploy tarot_visual_vocabulary_mcp.py:mcp

# Local
python tarot_visual_vocabulary_mcp.py
```

## Compositional Compatibility

Composes naturally with: stage_lighting, film_color_grading, heraldic_blazonry, patina_weathering

## Cost

Layer 1 + Layer 2 = 0 tokens (pure deterministic computation)
Only Claude's final creative synthesis uses LLM inference.
