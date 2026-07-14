# Obsidian Plugins, Inference, and Second Brain Research Summary
**Date:** 2026-07-13  
**Source:** Web searches on Obsidian frontmatter, plugins, inference/AI/local LLM, second brain, tag clouds, backlinks, glossaries/MOC.  
**Relevance:** Synthesis Ingestion Hub + Grok Build CLI documentation strategy.

## Key Findings on Frontmatter & Second Brain
- **Consistent YAML frontmatter** is the foundation of modern Obsidian second brain setups (2026 practices).
  - Core fields: `id` (stable unique), `title`, `date_created`, `modified` (auto), `type`, `tags` (YAML list only, no inline #), `status`, `source`/`provenance`, `summary`/`description`.
  - Type-specific extensions (project, meeting, chunk, code_module, etc.).
  - Enables: Dataview/Bases queries (like a database), graph coloring by tags, automation via templates, AI consumption as structured context (OKF pattern).
  - Best practices: Templates for new notes, Linter plugin for enforcement, Properties UI for easy editing (still writes clean YAML), consistent naming (no spaces, singular where possible).

- **Interconnectedness Features**:
  - **Backlinks**: Core plugin + sidebar. Semantic Backlinks plugin adds AI-suggested links using embeddings.
  - **Tag Clouds**: obsidian-tagcloud plugin (codeblock for visual clouds of tags/words/links; supports Dataview queries for filtered clouds).
  - **Glossaries / MOC (Map of Content)**: Text Generator plugin uses templates + frontmatter variables to auto-generate MOCs from tags or selections. Hotkey workflow.
  - **Graph View + Local Graph**: Core, enhanced by semantic plugins.

## Inference / AI Plugins (Local LLM Second Brain — 2026 State)
Obsidian + local Ollama (or similar) turns the vault into a private, offline second brain. Key plugins:

1. **Smart Connections** (Highly Recommended — Core for Semantic Layer)
   - Local embeddings (Ollama nomic-embed-text or mxbai-embed-large).
   - Vault-wide semantic search and related notes sidebar.
   - Link-building copilot: Suggests relevant notes/excerpts while writing.
   - "Smart Environment" data layer (auto-updates with vault changes).
   - Private, zero-setup, works on mobile. Embeddings in local `.smart-env/`.
   - Perfect for ingestion: Surface related chunks, GPS segments, planning notes semantically.

2. **Copilot for Obsidian**
   - Chat interface with vault RAG using local LLM (Ollama).
   - Automatically pulls relevant notes/context.
   - Supports thinking/reasoning tokens from local models.
   - Great for querying the ingestion hub ("What are the Valerie thresholds for vector quantization?").

3. **Text Generator**
   - Template-driven generation (hotkeys on notes/selections).
   - Templates support frontmatter variables (e.g., {{tags}}, {{summary}}).
   - Use cases: Auto MOC/glossary generation, meeting summaries, daily note expansion, custom outputs from frontmatter.
   - Excellent for enriching chunks or generating glossaries from tags.

4. **Other Strong Options**:
   - **Lumina**: All-in-one (multi-LLM, zero-config RAG, bidirectional MCP, autonomous agents). Local embeddings.
   - **Semantic Backlinks**: Inline link suggestions + related notes using local embeddings.
   - **Large Language Models** plugin: Multi-provider chat (local via Ollama/GPT4All + cloud).
   - **Semantic Vault MCP**: Exposes vault tools (read, search, Dataview, graph traversal) to external AI agents.
   - **Frontmatter Operator**: Bulk migration/enforcement of consistent schema (type, tags, etc.) across vault — useful for onboarding existing files.

## How Plugins Use Inference
- **Embeddings**: Notes/chunks (frontmatter + body or selected fields) embedded locally. Stored in vault-local files.
- **Semantic Search / Related Notes**: Cosine similarity on embeddings + optional frontmatter filters (tags, type, date, essence_score).
- **RAG / Chat**: Retrieve top-k semantically similar + metadata-filtered notes as context for LLM.
- **Generation**: Templates pull frontmatter into prompts (e.g., "Generate MOC for all notes with tags containing 'ingestion'").
- **Graph Enhancement**: Semantic suggestions for links; backlinks become richer with meaning.
- **Dataview/Bases Integration**: Many plugins work with or enhance queries on frontmatter.

## Open Wiki / LLM Wiki Pattern
- Obsidian vaults are naturally shaped like Open Knowledge Format (OKF): .md files with small YAML frontmatter + body.
- AI agents consume as curated, structured context.
- Frontmatter Operator and consistent schemas close the gap for machine readability.
- Result: Human-beautiful notes + graph + tag clouds + MOCs, while machines get parseable metadata + semantic embeddings for memory layers (vector indexes, Zep/Letta nodes with properties from frontmatter, Neo4j graph from links/tags).

## Recommendations for Ingestion Hub
- **Core Stack**: Templates + Linter (consistency) + Dataview/Bases (queries) + Smart Connections (semantic) + Text Generator (generation/MOC) + obsidian-tagcloud (visuals).
- **Start Simple**: Enforce core frontmatter schema on all new .md in synthesis-ingestion-hub/ and grok-build-cli docs/.
- **Inference First Win**: Smart Connections on the planning + augment + chunk notes — instantly surfaces connections between proposals, augmentation research, and implementation steps.
- **For Memory Layers**: Parse frontmatter YAML → metadata for USearch (filterable embeddings), Zep/Letta (structured nodes), Neo4j (properties + edges from links). Tags/keywords for sieve routing. IDs for provenance.
- **Valerie Role**: Archivist owns schema/templates; Risk Officer governs inference quality thresholds and enablement.

This research confirms frontmatter + these plugins deliver exactly the human-readable + machine-interconnected + inference-powered system desired. It slots perfectly with the augmentation layer (vector memory + light NLP) and Valerie governance.

**Sources**: Aggregated from Obsidian community docs, plugin pages (Smart Connections, Copilot, Text Generator, etc.), PKM/second brain guides, and frontmatter best practices articles (2026). All emphasize consistency, templates, local AI, and frontmatter as the structured layer.