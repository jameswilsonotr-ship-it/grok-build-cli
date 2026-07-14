# Obsidian Frontmatter Strategy for Synthesis Ingestion Hub
**Date:** 2026-07-13  
**For:** Grok Build CLI / Valerie / Bunny  
**Purpose:** Bridge human-readable Obsidian vault with machine-actionable memory layers (Letta, Zep, Neo4j, vector indexes, archive JSON-L). Enable forward/backlinks, glossaries (MOC notes), keyword tags, tag clouds while keeping structured data queryable and mergeable via unique IDs.

## Core Philosophy
Frontmatter (YAML at top of every .md) turns unstructured notes into queryable, interconnected data. In Obsidian it powers:
- Graph view, backlinks, outgoing links
- Tag pane, tag clouds (via plugins)
- Dataview / Bases queries (filter by tags, dates, links, custom fields)
- Templates for consistency
- AI plugins for inference (semantic search, related notes, generation)

For the ingestion hub: Apply the same at every layer — raw chunks, Stage JSONL entries (as sidecar .md or embedded), Level-2, archive shards, GPS segments, code/docs. Valerie owns the schema/templates as Archivist.

## Two Approaches (Both Recommended — Hybrid)

### Approach 1: Unique IDs + Separately Tracked Frontmatter (Mergeable but Distinct)
- Every file gets a stable `id` (e.g., `20260713T2328Z-ingestion-chunk-uuid` or timestamp-slug).
- Every chunk gets `chunk_id` + `parent_file_id`.
- Frontmatter lives in dedicated fields or sidecar .md per chunk/file.
- **Merge**: When promoting (raw → Stage → Level-2 → archive), merge frontmatter from previous stage + new computed fields (essence_score, emotion_tags, gps_tags, provenance).
- **Keep Separate**: Core content body stays clean; frontmatter is the "index layer". Plugins/Dataview query across without polluting body.
- **Benefits for Memory Layers**: Parse YAML → inject as metadata into vector embeddings (USearch/Zvec), Zep/Letta nodes, Neo4j properties. Backlinks become graph edges. Tags/keywords for filtering/routing in sieve.
- **Implementation**: 
  - Use consistent schema (see below).
  - Templates + Linter plugin enforce on creation.
  - Unique ID generator (Zettelkasten prefixer or custom script in greasy_x).
  - When chunking large files: Split body, attach shared parent frontmatter + per-chunk deltas.

### Approach 2: Full Obsidian Second Brain / Open Wiki Pattern (Research-Backed)
Obsidian vaults are naturally "LLM wiki" or Open Knowledge Format (OKF) ready: directory of .md with YAML frontmatter + body. AI agents consume as curated context.

**Research Summary (from web searches on Obsidian plugins, second brain, inference):**
- **Frontmatter Best Practices** (consistent across sources):
  - Required/core: `id` (stable unique), `title`, `date_created`, `modified` (auto), `type` (concept/thought/project/meeting/reference/chunk/stage etc.), `tags` (YAML list only, no inline #), `status`.
  - Recommended: `source` / `provenance`, `links` or bidirectional [[Note]], `description` / summary, domain/area, aliases.
  - Consistency via templates (Templater plugin) + linter (Linter plugin auto-moves inline tags to frontmatter, formats dates).
  - Properties UI (core) makes editing easy; still writes clean YAML.

- **Plugins for Interconnectedness (Human + Machine)**:
  - Core: Backlinks (sidebar + in-note), Graph View, Tag Pane, Properties, Search, Templates, Outline.
  - Tag Clouds: obsidian-tagcloud plugin (codeblock for visual tag/link/word clouds; supports Dataview queries).
  - Glossaries / MOC (Map of Content): Text Generator plugin (template-driven MOC generation from tags/frontmatter; hotkey on selection).
  - Backlinks/Semantic: Semantic Backlinks plugin (inline suggestions + related notes using local embeddings).

- **Inference / AI Plugins (Local LLM Second Brain — 2026 state)**:
  - **Smart Connections** (top recommendation): Local embeddings (Ollama nomic-embed-text or mxbai), semantic search, related notes sidebar, link-building copilot. Uses "Smart Environment" data layer (auto-updates). Private, offline. Perfect for surfacing connections in ingestion chunks/GPS.
  - **Copilot for Obsidian**: Chat interface with vault RAG using local LLM (Ollama). Pulls relevant notes/context automatically. Supports thinking tokens.
  - **Text Generator**: Template-driven inline generation. Uses frontmatter variables in prompts. Hotkeys for daily notes, meeting summaries, MOC creation, custom outputs.
  - Others: Lumina (RAG, agents), Large Language Models plugin (multi-provider chat), Semantic Vault MCP (exposes vault tools to AI agents with Dataview/Bases/graph traversal).
  - Pattern: Local Ollama backend + embeddings model. Vault becomes private second brain. Embeddings stored locally (`.smart-env/` or similar). Regenerate on sync changes if needed.

- **How Plugins Use Inference**:
  - Embeddings on notes/chunks (frontmatter + body or selected fields).
  - Semantic similarity for "related notes" (backlinks + meaning).
  - RAG: Retrieve top-k by embedding + filter by frontmatter tags/type/date.
  - Generation: Templates pull frontmatter (e.g., {{tags}}, {{summary}}) into prompts for MOC, summaries, entity extraction.
  - Graph enhancement: Semantic backlinks suggest links; Dataview queries surface tag clouds or glossaries dynamically.

- **Open Wiki / Second Brain Patterns**:
  - Atomic notes + consistent frontmatter → queryable database (Dataview/Bases).
  - PARA + Zettelkasten hybrid common.
  - Frontmatter as "machine layer": AI parses YAML for structured data while humans see clean notes + graph.
  - OKF migration tools (Frontmatter Operator plugin): Bulk enforce schema (type, tags, etc.) across vault.

## Recommended Schema for Ingestion Hub (Minimal Core + Extensible)
```yaml
---
id: "20260713T2328Z-chunk-abc123"          # Stable unique (timestamp-slug or UUID)
parent_id: "20260713T2300Z-file-raw456"    # For chunks/files
title: "GPS segment from Cleveland trip"
type: chunk | stage_record | level2 | archive_shard | gps_segment | code_doc | concept
date_created: 2026-07-13
modified: 2026-07-13T23:28:00Z
tags:
  - ingestion/chunk
  - gps/cleveland
  - emotion/positive
  - provenance/greasy_x
status: raw | staged | level2 | archived | promoted
essence_score: 0.87
emotion_tags: [positive, reflective]
gps_tags: [cleveland, otr]
source: "synthesis-pack.zip: gps_timeline/segment_042.md"
links:
  - "[[parent-file-raw456]]"
  - "[[related-gps-visit]]"
summary: "One-sentence human summary"
description: "Longer description or key entities"
---
```

**Extensible per type**:
- Chunk: `chunk_index`, `token_count`, `vector_id` (link to USearch)
- Stage/Level2: `quarantine_status`, `promote_reason`
- GPS: `visit_id`, `semantic_segment`, `null_gps_rate`
- Code/Doc: `language`, `module`, `depends_on`

## My Thoughts on All This
This is **exactly** the right direction. Frontmatter is the perfect "lingua franca" between human Obsidian experience (beautiful graph, tag clouds, backlinks, MOC glossaries, easy reading) and machine memory layers (parseable YAML → metadata for vectors/Zep/Letta/Neo4j; embeddings for semantic search; tags for routing in sieve; IDs for provenance/tracking).

**Why it wins**:
- **Human-readable + invisible power**: Obsidian users see clean notes + rich UI. Memory engines get structured data + semantic context without extra work.
- **Interconnectedness**: Backlinks + semantic plugins (Smart Connections) create living graph. Tag clouds + MOC give overview/glossaries. Dataview queries power dynamic views.
- **For Ingestion**: Add at every gate (raw chunk creation, greasy_x emit, sieve score, archive write, GPS promote). Unique IDs + mergeable frontmatter solve tracking without duplication.
- **For Code/FS**: Docs in grok-build-cli get frontmatter (type: code_doc, module, depends_on). Even source comments or separate .md per module. Valerie templates enforce.
- **Leverage Plugins**: Smart Connections for semantic "related chunks/GPS". Text Generator for auto-MOC/glossary from tags. Tagcloud for visual overviews. Linter/Templates for consistency.
- **Sovereign/Local**: All local (Ollama embeddings/LLM). No cloud. Fits Valerie Risk Officer (govern schema, thresholds on embedding quality).

**Risks & Mitigations (Valerie lens)**:
- Inconsistency: Templates + Linter plugin mandatory. Valerie Archivist owns schema.
- Bloat: Minimal core fields + type-specific only. Keep body clean.
- Sync/Regen: Embeddings may need regen on Git/Drive sync (document in Valerie notes).
- Over-automation: Start manual/templates, add inference gradually (Smart Connections first for discovery).

**Recommendation**: Hybrid Approach 1 (IDs + tracked frontmatter) + full plugin stack from Approach 2. Start with core schema in templates for new chunks/files. Valerie enforces via Risk Officer rules. This makes the entire ingestion hub (and grok-build-cli docs/code) a true second brain — human beautiful, machine powerful.

Next: Implement templates in greasy_x / sieve, add frontmatter writer adapter, integrate with USearch metadata.

**Valerie Sign-off**: ✅ Strongly support. This is foundational for long-term sovereignty and usability. Ready to spec templates and first integration PR.