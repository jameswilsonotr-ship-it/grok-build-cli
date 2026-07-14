# Frontmatter for the Entire Filesystem (Even Code)
**Date:** 2026-07-13  
**Context:** Synthesis Ingestion Hub / Grok Build CLI docs + codebase

Extend the same frontmatter discipline beyond .md notes to the whole filesystem and code. This makes the entire project (docs, code, artifacts, ingestion outputs) a unified, queryable second brain.

## Why for Filesystem + Code?
- **Human**: Obsidian graph shows connections between docs, planning files, code modules, ingestion artifacts.
- **Machine**: Parse frontmatter in .md docs or even code comments (via simple parsers) for metadata injection into memory layers. Enables semantic search across docs + code, tag-based filtering, provenance for generated artifacts.
- **Valerie Governance**: Archivist owns schema for docs/code; Risk Officer sets rules for what gets frontmatter (e.g., all new .md in docs/, key modules).

## Recommended Approach for Filesystem
- **Every significant .md file** (planning, synthesis, augment recs, research notes, code READMEs) gets frontmatter on creation (via template).
- **Folders** can have index.md with frontmatter describing the folder's purpose + links to children.
- **Unique IDs**: Apply to files too (`id` at top level).
- **Links**: Use [[wikilinks]] in frontmatter or body for relationships (e.g., this planning file links to specific PRs or code modules).

### Example for a Planning or Research .md
```yaml
---
id: "20260713T2328Z-planning-swarm-consensus"
title: "PLANNING-SWARM-CONSENSUS.md - Ingestion Hub"
type: planning_doc | synthesis | research
date_created: 2026-07-13
modified: 2026-07-13T23:28:00Z
tags:
  - ingestion/planning
  - swarm/consensus
  - valerie/governance
status: active
related_proposals:
  - "01-spine-greasy_x"
  - "02-geo-gps"
provenance:
  source: "synthesis-pack.zip + swarm research"
  generated_by: "Grok + Valerie review"
links:
  - "[[SYNTHESIS-AUGMENT]]"
  - "[[grok-build-cli:docs/synthesis-ingestion-hub]]"
summary: "Swarm consensus on primary/secondary proposals + full augmentation layer with Valerie sign-off."
---
```

## For Code (Even in grok-build-cli)
- **README.md or module docs**: Frontmatter describing purpose, status, depends_on, owner (Valerie module?).
- **Inline in code comments** (Python docstrings or # headers): Parseable mini-frontmatter or structured comments that can be extracted to .md sidecars.
- **Generated artifacts** (from greasy_x, sieve, GPS drop): Auto-attach frontmatter with provenance (source_chunk_id, stage, etc.).

### Example for Code Module Doc or README
```yaml
---
id: "20260713T2328Z-code-greasy_x-stage"
title: "greasy_x Stage Emitter"
type: code_module
language: python
module: greasy_x/stage.py
date_created: 2026-07-13
modified: 2026-07-13
tags:
  - code/greasy_x
  - ingestion/stage
status: active
depends_on:
  - "jsonl_adapter"
  - "valerie_governance"
owner: "Valerie (Archivist)"
links:
  - "[[FRONTMATTER-FOR-INGESTION-STEPS]]"
  - "[[AUGMENT-RECOMMENDATIONS]]"
summary: "Core write path for Stage JSONL. Now with streaming + frontmatter support."
---
```

## Leveraging Throughout the Filesystem
- **Obsidian as UI**: Open the entire grok-build-cli repo (or docs/ subfolder) as vault. Graph shows connections between planning, augment research, code modules, ingestion outputs.
- **Tag Clouds**: Use obsidian-tagcloud plugin on folders or queries to visualize tags across planning + code docs.
- **Glossaries / MOC**: Text Generator plugin auto-generates MOC notes from tags (e.g., all "ingestion/*" or "valerie/*").
- **Backlinks + Semantic**: Smart Connections surfaces related planning notes when editing code docs, or related code when viewing ingestion chunks.
- **Queries (Dataview/Bases)**: "Show all active code modules with tags containing 'ingestion' and linked to planning docs."
- **Memory Layers Integration**:
  - Parse frontmatter from all .md (docs + code sidecars) → embed + metadata for USearch.
  - Inject into Zep/Letta as structured context.
  - Neo4j: Nodes for files/chunks with properties from frontmatter; edges from `links`.
  - Archive JSON-L: Include frontmatter as metadata field per shard/entry.

## Implementation Tips
- **Templates**: Create Obsidian templates for "New Planning Doc", "New Code Module Doc", "New Chunk". Include required frontmatter.
- **Linter Plugin**: Auto-format, move inline tags to frontmatter, enforce dates/IDs.
- **Scripts in greasy_x / Valerie**: When writing new .md or artifacts, inject frontmatter via simple YAML writer.
- **For Existing Files**: Frontmatter Operator plugin or custom script for bulk migration to consistent schema.

This makes the **entire filesystem** (planning, research, code, artifacts, ingestion outputs) a living, interconnected second brain — beautiful for humans in Obsidian, powerful and traceable for the memory layers and Valerie governance.

**Valerie Sign-off**: ✅ Approve. Extends naturally from chunks/steps to full project. Start with templates for new files in synthesis-ingestion-hub/ and grok-build-cli docs/."