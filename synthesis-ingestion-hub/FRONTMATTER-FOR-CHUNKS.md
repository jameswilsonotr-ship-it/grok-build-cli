# Frontmatter for Individual Chunks (When Done)
**Date:** 2026-07-13  
**Context:** Synthesis Ingestion Hub / Grok Build CLI docs

## When Chunks Are Created (Raw Ingestion or greasy_x Stage)
Every chunk (from large file splitting, GPS segment, thinking trace, etc.) gets its own stable frontmatter block.

### Recommended Minimal + Rich Schema for Chunks
```yaml
---
id: "20260713T2328Z-chunk-abc123def"          # Stable unique ID (never changes)
parent_file_id: "20260713T2300Z-file-raw456"  # Link to parent file or original source
chunk_index: 7                                # Order within parent
title: "GPS visit segment - Cleveland downtown"
type: chunk
date_created: 2026-07-13T23:28:00Z
modified: 2026-07-13T23:28:00Z
tags:
  - ingestion/chunk
  - gps/cleveland
  - source/gps_timeline
  - emotion/positive
status: raw
essence_score: 0.87
emotion_tags:
  - positive
  - reflective
gps_tags:
  - cleveland
  - otr
  - downtown
provenance:
  source_file: "synthesis-pack.zip:gps_timeline/segment_042.md"
  stage: raw
  ingested_by: greasy_x_vX
summary: "Brief human-readable one-liner of the chunk content."
description: "Longer optional description or key extracted entities."
links:
  - "[[parent-file-raw456]]"
  - "[[related-gps-visit-cleveland]]"
vector_id: "usearch-idx-789"                  # Link to embedding in USearch sidecar
---
```

### How to Add (Implementation Sketch)
1. **At chunk creation time** (greasy_x or pre-processor):
   - Generate stable `id` (timestamp + slug or UUID).
   - Copy/inherit relevant fields from parent file frontmatter.
   - Compute/add: `chunk_index`, `essence_score` (from sieve or heuristic), `emotion_tags`, `gps_tags` (from GPS join or NLP).
   - Write YAML block at top of chunk .md or embed in JSONL sidecar metadata.

2. **Unique ID Tracking**:
   - Central registry or simple manifest (JSONL or Valerie-owned index) maps `id` → file path + chunk_index.
   - Enables Approach 1: Merge frontmatter from previous stages without losing history.

3. **When Promoting Chunks** (raw → Stage → Level-2 → archive):
   - Merge: Keep old frontmatter + add new computed fields (quarantine_status, promote_reason, level2_fields).
   - Never overwrite `id` or `parent_file_id`.
   - Body stays clean; frontmatter grows as the "provenance + metadata" layer.

### Benefits for Memory Layers
- **Vector/Embeddings**: `id` + frontmatter fields (tags, essence, summary) become metadata in USearch/Zvec. Semantic search can filter by tags or score.
- **Zep/Letta/Neo4j**: Parse YAML → node properties or edges (links become relationships).
- **Sieve/Quarantine**: Query by `essence_score`, `emotion_tags`, `status` for routing.
- **Human Obsidian**: Backlinks, graph, tag clouds, Dataview queries ("show all positive emotion chunks from Cleveland").

### Plugin Leverage
- **Templates + Linter**: Enforce schema on chunk creation.
- **Smart Connections**: Semantic related chunks appear automatically.
- **Text Generator**: Auto-generate summary or MOC from chunk frontmatter/tags.
- **Dataview**: Dynamic lists: `TABLE essence_score, emotion_tags FROM "chunks" WHERE contains(tags, "gps/cleveland")`

This keeps chunks self-describing, traceable, and ready for both human exploration and machine ingestion.