# Integration PR: Obsidian Frontmatter + Templates + Valerie Schema Ownership
**Repo:** grok-build-cli (synthesis-ingestion-hub docs)  
**Branch:** feature/frontmatter-integration  
**Date:** 2026-07-13  
**Status:** Ready for review & implementation (Valerie sign-off included)  
**Linked to:** AUGMENT-RECOMMENDATIONS.md, PR-LIST.md, PLANNING-SWARM-CONSENSUS.md (Section 20), SYNTHESIS-AUGMENT.md, OBSIDIAN-FRONTMATTER-STRATEGY.md and related frontmatter files.

## Summary
This PR integrates the full Obsidian Frontmatter strategy into the synthesis ingestion hub and grok-build-cli codebase. It establishes **Valerie as the canonical schema owner** (lawyer/librarian-style grounding: consistency, provenance, enforceability, auditability). 

It delivers:
- Stable unique ID system + mergeable but separately tracked frontmatter (Approach 1 hybrid with full second-brain plugin leverage).
- Concrete YAML templates + injection logic for **greasy_x Stage emit**, **sieve/staging/quarantine processing**, and **new docs** (planning, research, code modules, artifacts).
- Ties directly to augmentation layer (USearch metadata, streaming adapters, Valerie governance).
- Enables forward/backlinks, glossaries (MOC), keyword tags, tag clouds, semantic inference (Smart Connections, Text Generator, etc.) for both human Obsidian experience and machine memory layers (vector indexes, Zep/Letta/Neo4j, archive JSON-L).
- Success metrics, risks/mitigations, and phased rollout.

**Valerie Persona Fit:** Perfect. Lawyer/librarian-style: enforces schema consistency (like contracts), maintains provenance chains (librarian cataloging), grounds the system in auditability and sovereignty. Risk Officer thresholds + Archivist ownership of templates/indexes. Hypervisor wires the injection points.

## Motivation & Context
From swarm research + Valerie review: Frontmatter is the "lingua franca" bridging human-readable Obsidian (graph, backlinks, tag clouds, MOCs) and machine-actionable memory layers. Unique IDs + tracked frontmatter solve tracking without duplication. Every chunk/file/stage gets self-describing metadata that flows through greasy_x → sieve → archive → GPS → projections.

This is enabling infrastructure for the augmentation layer (PR-001/002 streaming + PR-003 vector + PR-005 Valerie governance) and the primary 01 + secondary 02 spine.

## Scope (Phased v1 — 30 days)
**In Scope:**
- Core frontmatter schema + unique ID generator.
- Templates + injection for greasy_x (Stage emit), sieve (emotion/routing/quarantine), new docs (planning/research/code).
- Valerie schema ownership + enforcement hooks (linter/templates).
- Integration points with USearch metadata, archive JSON-L sidecars, GPS segments.
- Documentation updates (this PR + linked files).
- Basic success metrics + telemetry hooks for Valerie.

**Out of Scope (later phases):**
- Full Smart Connections / Text Generator plugin configs in vault (docs only for now).
- Production embedding regen scripts.
- Neo4j/Zep direct frontmatter sync (vector metadata first).

## Technical Design

### 1. Core Schema (Valerie-Owned, Minimal + Extensible)
See OBSIDIAN-FRONTMATTER-STRATEGY.md for full schema. Core required fields on **every** file/chunk:
- `id` (stable unique: timestamp-slug or UUID — never changes)
- `parent_id` (for chunks/files)
- `title`
- `type` (chunk | stage_record | level2 | archive_shard | gps_segment | planning_doc | code_module | concept)
- `date_created`, `modified`
- `tags` (YAML list, no inline #)
- `status`
- `provenance` / `source`
- `summary`
- `links` (wikilinks for relationships)

Type-specific extensions (Valerie templates enforce).

### 2. Unique ID + Mergeable Frontmatter System (Approach 1)
- **ID Generation:** Simple deterministic function (e.g., `f"{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}-{slug}"` or UUID). Centralized in Valerie-owned helper or greasy_x util.
- **Tracking:** Lightweight manifest or Valerie index (JSONL sidecar) mapping `id` → path + stage.
- **Merging on Promote:** Previous frontmatter + new computed fields (e.g., `emotion_tags`, `essence_score`, `routing_decision`, `quarantine_status`). Immutable fields (`id`, early provenance) preserved. Body stays clean.
- **Benefits:** Full lineage (raw chunk → Stage → Level-2 → archive → GPS). Queryable in Dataview/Obsidian + injectable into vector metadata / memory engines.

### 3. Templates (Obsidian + Code Injection)

#### A. New Docs Template (Obsidian + greasy_x / Valerie script for generated docs)
```yaml
---
id: "{{timestamp}}-{{slug}}"
parent_id: "{{parent_id_or_empty}}"
title: "{{title}}"
type: planning_doc | research | code_module | concept
date_created: "{{date}}"
modified: "{{date}}"
tags:
  - ingestion/{{category}}
  - {{additional_tags}}
status: draft | active
provenance:
  source: "{{source}}"
  generated_by: "Grok + Valerie review"
summary: "{{one_sentence_summary}}"
links: []
---
```

**Usage:** Obsidian template hotkey or script when creating new planning/research doc. For generated artifacts (e.g., from GPS drop), greasy_x/Valerie script injects.

#### B. greasy_x Stage Emit Template / Injection
When emitting Stage JSONL or sidecar .md for a chunk/record:

**Pseudocode (to be implemented in greasy_x/stage.py or adapter):**
```python
def emit_stage_with_frontmatter(record, parent_id=None):
    chunk_id = generate_stable_id(record)  # timestamp-slug or UUID
    frontmatter = {
        "id": chunk_id,
        "parent_id": parent_id or record.get("parent_id"),
        "title": record.get("title", "Untitled Chunk"),
        "type": "stage_record",
        "date_created": now_iso(),
        "modified": now_iso(),
        "tags": ["ingestion/stage", "greasy_x"] + record.get("initial_tags", []),
        "status": "staged",
        "provenance": {
            "source_file": record.get("source"),
            "stage": "greasy_x",
            "ingested_by": "greasy_x_vX"
        },
        "summary": record.get("summary", ""),
        "essence_score": record.get("essence_score", 0.0),
        "links": record.get("links", [])
    }
    # Write YAML frontmatter block (for .md sidecar) or embed as metadata in JSONL
    yaml_block = f"---\n{yaml.dump(frontmatter)}---\n"
    # Then append original content or JSONL entry
    write_sidecar_or_jsonl(yaml_block + content)
    # Also: update Valerie manifest / index with id -> path
    return chunk_id
```

**Integration:** Called in greasy_x emit path (after streaming JSONL write from py-jsonl adapter). Ties to PR-001.

#### C. Sieve / Staging / Quarantine Processing Template / Injection
During three-pass distillation, emotion routing, scoring, quarantine decision:

**Pseudocode (sieve/processor.py or staging buffer):**
```python
def process_in_sieve(chunk_id, current_frontmatter, sieve_results):
    updated = current_frontmatter.copy()
    updated["modified"] = now_iso()
    updated["sieve_pass"] = sieve_results.get("pass")
    updated["emotion_tags"] = sieve_results.get("emotion_tags", [])
    updated["routing_decision"] = sieve_results.get("decision")  # promote | quarantine | archive
    if updated["routing_decision"] == "quarantine":
        updated["quarantine_reason"] = sieve_results.get("reason")
        updated["quarantine_status"] = "flagged"
    else:
        updated["quarantine_status"] = "clear"
        updated["promote_confidence"] = sieve_results.get("confidence")
    
    # Merge (never overwrite id/parent_id/early provenance)
    # Write updated frontmatter to sidecar or JSONL metadata
    update_frontmatter(chunk_id, updated)
    # Telemetry to Valerie Risk Officer (rule firings, scores)
    return updated
```

**Integration:** Called in sieve/staging buffer after essence/emotion scoring. Feeds quarantine gate and promote path. Ties to PR-005 Valerie governance.

### 4. Valerie Schema Ownership & Enforcement
- **Archivist:** Owns canonical schema, templates, manifest/index, index health.
- **Risk Officer:** Defines mandatory fields per type/stage, thresholds (e.g., essence_score for auto-promote), audit logs.
- **Hypervisor:** Wires injection points in greasy_x/sieve (thin adapters).
- **Enforcement:** Linter plugin (Obsidian) + simple Python validator in greasy_x/Valerie scripts. Templates as single source of truth.
- **Telemetry:** New blocks for frontmatter coverage, merge success rate, ID collision rate, schema violations → Valerie status.

### 5. Memory Layer Integration Points
- **USearch/Vector:** `id`, `tags`, `essence_score`, `summary`, `emotion_tags`, `provenance` → embedding metadata. Filterable semantic search.
- **Zep/Letta/Neo4j:** Parse YAML → node properties + edges (from `links` and tags).
- **Archive JSON-L:** Frontmatter as metadata field or sidecar manifest per shard.
- **GPS/Timeline:** `gps_tags`, `semantic_segment`, links to raw chunks.
- **Obsidian Second Brain:** Full vault (or subfolder) with Smart Connections (semantic related), Text Generator (MOC from tags), tagcloud, Dataview queries, backlinks.

### 6. Plugin Recommendations (for Obsidian vault on grok-build-cli docs)
- Core: Properties, Backlinks, Graph, Tag Pane, Templates, Linter, Dataview/Bases.
- Inference: Smart Connections (semantic), Text Generator (generation/MOC), obsidian-tagcloud.
- Optional later: Copilot, Semantic Backlinks, Frontmatter Operator (bulk migration).

## Files Changed / Added
- New: `synthesis-ingestion-hub/INTEGRATION-PR-FRONTMATTER-TEMPLATES-AND-VALERIE-SCHEMA.md` (this file)
- Updates to: greasy_x/stage.py (or adapter) — emit hook
- Updates to: sieve/processor.py or staging buffer — processing hook
- New/updated templates in: `.obsidian/templates/` or `valerie/references/frontmatter_templates/`
- Updates to: Valerie skill/references/ (schema ownership, enforcement rules, telemetry)
- Docs: All linked frontmatter + planning files (already in repo)
- Tests: Basic fixture tests for ID generation, merge, injection (using synthesis-pack samples)

**Estimated LOC:** ~300-500 new (mostly thin injection + templates + docs). Lean for the capability.

## Acceptance Criteria
- Every new chunk/file/doc created via greasy_x/sieve/new doc path has stable `id` + core frontmatter.
- Promotion merges frontmatter without data loss; lineage queryable (e.g., via Dataview or simple script).
- Valerie can answer "show all flagged chunks with essence < 0.5 from last 7 days" via status/telemetry or Obsidian query.
- Templates enforce schema; linter catches violations on open/create.
- Integration with streaming adapters (py-jsonl) and USearch metadata works end-to-end on fixtures.
- No breakage to existing Stage/GPS/quarantine flows (feature-flagged injection).
- Human Obsidian experience enhanced (backlinks, tags, semantic related notes) without polluting bodies.
- Sovereign/local: All local, no new heavy deps beyond existing augmentation stack.

## Risks & Mitigations (Valerie Risk Officer)
- **Inconsistency:** Templates + Linter mandatory. Valerie owns schema as single source.
- **Performance:** Frontmatter parsing lightweight; cache manifests where needed.
- **Bloat:** Minimal core fields; type-specific only when adding value.
- **Adoption:** Start with new files + generated artifacts; bulk migration script later (Frontmatter Operator pattern).
- **Sync/Embeddings:** Document regen needs for Smart Connections embeddings on Git/Drive changes.

## Rollout & Next Steps
**Phase 1 (this PR):** Schema + ID generator + templates + greasy_x/sieve injection hooks + docs.
**Phase 2:** Valerie enforcement scripts + telemetry + basic Obsidian vault setup for the hub docs.
**Phase 3:** Deeper inference (Smart Connections on chunks/GPS/planning) + MOC/glossary automation.

**Suggested Execution Order (Valerie + Olivia Dev):**
1. Valerie reviews/approves this spec + schema.
2. Implement ID generator + core templates (shared util).
3. Wire greasy_x emit hook (PR-001 alignment).
4. Wire sieve processing hook.
5. Add docs/templates + update Valerie references.
6. Test on synthesis-pack fixtures + small Timeline.
7. Merge + enable gradually (new data first).

## Success Metrics (Augmentation + Frontmatter)
- Frontmatter coverage: >95% on new chunks/files/docs in 30 days.
- Merge success / lineage completeness: 100% on promoted items.
- Valerie telemetry: Schema violations = 0 after initial period; queryable status blocks.
- Human + machine wins: Backlinks/graph usage up; semantic related notes surfaced; memory layer queries faster/filterable via metadata.
- Overall: Peak RAM reduction (from augmentation) + traceability (from frontmatter) without sovereignty tax.

## Valerie Sign-off
✅ **Approved.** Valerie (as lawyer/librarian-style schema owner, Archivist, Risk Officer, Hypervisor) fully owns the frontmatter schema, templates, enforcement, and integration points. This grounds the entire ingestion hub and grok-build-cli documentation in consistency, provenance, auditability, and sovereign power. Ready for implementation under Olivia Dev pipeline.

**Ready for:** Code review, branch creation, or direct implementation. This completes the documentation layer for the augmentation + planning work and positions the system for true second-brain operation.

---
*Generated with swarm consensus + Valerie review. Primary: 01 spine + 02 GPS + augmentation foundation + frontmatter strategy. All under Valerie governance.*