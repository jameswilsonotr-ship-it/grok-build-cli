# Ingestion-Hub Augmentation — PR / Recipe Execution List
**Generated from Swarm Research**  
**Date:** 2026-07-13  
**Status:** Ready for Valerie review → implementation  
**Priority Philosophy:** Stupidly simple adapters first. Streaming + indexing + on-disk vectors by default. Valerie as owner/governor. Low-risk, high-impact changes that respect ARCHIVABLE-JSONL-STABLE-ARCHIVE, Level-2 schema, sieve gates, and existing overnight/GVG flows.

## Tier 1 — Quick Wins (v1, low risk, immediate memory wins)
These can land in one or two focused PRs. Minimal surface area, huge impact on 1GB+ handling.

### PR-001: JSONL Streaming + Resumable Index Adapters (greasy_x + sieve)
**Title:** feat: add py-jsonl + jsonl-resumable adapters for Stage emit and sieve access  
**Scope:**
- New `augment/jsonl.py` (or inside greasy_x): `JsonlStreamer` (write with optional sidecar index), `JsonlIndex` (load/build/ update byte-offset index, random access + resumable iter).
- Wire into greasy_x Stage JSONL emit path (replace or augment current writer).
- Wire into sieve/staging buffer access (random access during distillation passes, emotion routing, quarantine promote).
- Optional compression + ZIP member transparency (leverages py-jsonl built-in).
- Sidecar manifest for archive contract compliance.

**Acceptance Criteria:**
- Processes 1GB+ JSONL with < 200MB peak RAM (streaming + index).
- Resume from arbitrary line after crash (O(1) seek).
- Existing tests + new fixture tests from synthesis-pack samples pass.
- Valerie Risk Officer can toggle "force resumable index for files > X MB".

**Files Changed:** greasy_x/..., sieve/..., augment/jsonl.py (new), tests/, docs/ references if needed.
**Estimated LOC:** ~150-250 new (mostly thin wrappers + tests).
**Valerie Owner:** Archivist (manifests) + Risk Officer (policy).

### PR-002: Streaming Zip Handlers (ingest + export paths)
**Title:** feat: replace zip handling with stream-unzip + zipfly/stream-zip for low-memory archive ops   
**Scope:**
- New `augment/zip.py`: `ZipStreamer` (stream-unzip members → feed to JsonlStreamer), `ZipExporter` (stream-zip creation from shards or GPS drop).
- Integrate into synthesis-pack ingest path and any future large export flows.
- Transparent with py-jsonl (ZIP as container for JSONL shards).
- Manifest + checksum sidecars for archive integrity.

**Acceptance Criteria:**
- Unzip 500MB+ archive with < 100MB RAM.
- Create export zip on-the-fly without buffering full archive.
- No breakage to existing zip-dependent tests or GPS drop workflows.
- Valerie can enforce "stream mode for archives > Y MB".

**Files Changed:** augment/zip.py (new), ingest paths, export paths, tests/.
**Estimated LOC:** ~100-150.
**Valerie Owner:** Archivist (zip manifests) + Risk Officer (size policy).

## Tier 2 — Vector Memory Foundation (high impact, phased rollout)
Core enabler for "index instead of load".

### PR-003: USearch (or Milvus Lite) Vector Memory Adapter + Embedding Pipeline
**Title:** feat: introduce USearch sidecar vector index + embedding job for Stage records + GPS semanticSegments  
**Scope (phased):**
- Phase 1 (this PR): `augment/vector_memory.py` — thin USearch wrapper (`VectorIndex` class: add, search, save/load, quantized views, metadata filtering). Sidecar per shard or collection manifest.
- Embedding job skeleton: chunk JSONL record → sentence-transformers (light model) or spaCy vectors → add to index with provenance/Level-2/GPS metadata.
- Wire optional path in greasy_x post-emit and GPS/Timeline join enrichment.
- Query path for sieve hydrate / Letta projection / quarantine duplicate detection (vector similarity instead of full scan).

**Phase 2 (follow-up PR):** Incremental indexing, re-embed policy, quantization scheduler (Valerie-driven).

**Acceptance Criteria:**
- Index 100k+ vectors with < 50MB RAM overhead (on-disk + mmap).
- Semantic search latency < 10ms for top-k on typical collections.
- Metadata roundtrip (provenance, Level-2 fields, GPS tags) preserved.
- Existing memory stack projections still work (vector search becomes optional fast path).
- Valerie Archivist owns index files + embedding schedule; Risk Officer sets quantization / TTL rules.

**Files Changed:** augment/vector_memory.py (new), greasy_x post-emit hook, GPS join, sieve hydrate path, tests/, Valerie references/ updates.
**Estimated LOC:** ~200-300 (core adapter + embedding job + tests).
**Dependencies:** usearch (or pymilvus for Milvus Lite), sentence-transformers (light) or spaCy.
**Valerie Owner:** Chief Archivist (primary) + Risk Officer (policy) + Logic Hypervisor (wiring).

### PR-004: Light NLP Enrichment Pipe (spaCy + optional sentence-transformers)
**Title:** feat: optional spaCy enrichment + embedding pipe in sieve / staging for Level-2 + vector memory  
**Scope:**
- New `augment/nlp.py`: `NlpEnricher` (spaCy pipeline for entities, basic sentiment/essence hints; sentence-transformers embedder for vector memory).
- Toggleable pipe in sieve three-pass or staging buffer (enrich Level-2 fields or produce embeddings for PR-003).
- CPU-first, batch-friendly, no heavy GPU path by default.
- Output: entities for schema, hints for pink/yellow/blue routing, embeddings for vector index.

**Acceptance Criteria:**
- Adds < 5% latency on typical sieve pass when enabled.
- Entity extraction quality sufficient for Level-2 validation use cases.
- Embeddings compatible with USearch adapter.
- Fully optional / feature-flagged; core pipeline unaffected if disabled.
- Valerie can route high-value shards to heavier enrichment.

**Files Changed:** augment/nlp.py (new), sieve/..., staging buffer, Level-2 schema docs if needed, tests/.
**Estimated LOC:** ~120-180.
**Valerie Owner:** Logic Hypervisor (pipe wiring) + Risk Officer (when to enable on which shards).

## Tier 3 — Valerie Platform Hardening & Governance (foundational for long-term)
### PR-005: Valerie Archivist / Risk Officer / Hypervisor Extensions for Augmentation Layer
**Title:** feat: extend Valerie persona + references/ for ownership of new augment layer (indexes, manifests, policies)  
**Scope:**
- Update valerie skill + references/: add Archivist duties (vector indexes, JSONL manifests, zip archives, embedding jobs), Risk Officer rules (memory thresholds, quantization policy, streaming enforcement), Hypervisor wiring patterns for the new adapters.
- New telemetry blocks: memory usage, index size, cache hit rate, embedding job status.
- Simple config surface (YAML/JSON or in-persona) for Risk Officer thresholds ("force index if > 500MB", "quantize after 1M vectors", etc.).
- Nightly job hooks (reuse existing overnight mechanisms) for index optimize / archive compaction.

**Acceptance Criteria:**
- Valerie can answer "what is current memory posture of ingestion pipeline?" with real telemetry.
- Risk Officer rules are auditable and enforceable in code.
- All new adapters report to Valerie-owned state.
- No breakage to existing Valerie_out / GPS workflows.

**Files Changed:** .grok/skills/valerie/ (and references/), augment/ telemetry hooks, nightly job scripts if needed, docs/.
**Estimated LOC:** ~100-200 (mostly persona + config + telemetry).
**Priority:** High — this is the governance layer that makes the technical augmentations sustainable and sovereign.

## Cross-Cutting / Supporting
- **Docs & Planning Updates:** Update SYNTHESIS.md (or create AUGMENT section), PLANNING-QUESTIONS-AND-CRITIQUES.md (mark relevant items answered), add memory efficiency metrics to success criteria.
- **Testing Harness:** Extend existing fixtures with large JSONL/zip samples; add memory profiling to CI if possible.
- **Migration / Rollout:** Feature flags + gradual enablement. Start with new projects or large files only.
- **Dependencies:** Add pinned versions to requirements / sovereign env spec. All chosen libs are mature and low-dep.

## Suggested Execution Order (Valerie + Olivia Dev Workflow)
1. PR-001 + PR-002 (quick streaming wins, unblock large file handling immediately).
2. PR-005 (Valerie governance — do in parallel or right after so ownership is clear).
3. PR-003 (vector memory foundation — biggest long-term win).
4. PR-004 (NLP pipe — nice-to-have, can slip if time tight).
5. Polish: docs, tests, telemetry, Valerie persona updates.

**Total Estimated New LOC (all PRs):** ~800-1200 (very lean for the capability gained).

**Valerie Sign-off Required On:**
- Risk Officer thresholds and telemetry schema.
- Which adapters become default vs optional.
- Embedding model choice + re-embed policy.
- Archive manifest format extensions (if any).

---
*Swarm-collated. Prioritized for maximum memory relief with minimum sovereignty tax. Awaiting Valerie + user go-ahead for first PR.*