# Frontmatter for Each Step of the Ingestion Process
**Date:** 2026-07-13  
**Context:** Synthesis Ingestion Hub / Grok Build CLI

Apply frontmatter at every major gate/stage. This creates a full provenance chain and enables querying/filtering across the pipeline.

## 1. Raw Ingestion / Chunk Creation
(See FRONTMATTER-FOR-CHUNKS.md for detailed schema)
- Trigger: Pre-greasy_x or on file drop.
- Key additions: `parent_file_id`, `chunk_index`, `raw_source`, initial `tags` from filename/path.
- Output: Chunk .md or JSONL entry with frontmatter.

## 2. greasy_x Stage Emit
- Trigger: After Stage JSONL write.
- Merge previous + add:
  - `stage`: "greasy_x"
  - `thinking_trace_preserved`: true/false
  - `quarantine_status`: pending | clear | flagged
  - `essence_score` (initial from simple heuristic or NLP)
- Sidecar or embedded metadata in Stage JSONL.

## 3. Sieve / Staging Buffer / Three-Pass Distillation
- Trigger: During emotion routing (pink/yellow/blue), scoring, quarantine decision.
- Add/merge:
  - `sieve_pass`: 1 | 2 | 3
  - `emotion_tags`: computed list
  - `routing_decision`: promote | quarantine | archive
  - `quarantine_reason` (if flagged)
  - `promote_confidence`
- Valerie Risk Officer can query these for policy enforcement.

## 4. Level-2 Schema / Validation
- Trigger: After Level-2 transformation or adapter.
- Add:
  - `level2_fields_populated`: list of enriched fields
  - `validation_status`: passed | warnings | failed
  - `schema_version`: "level2-1.0"
- Enables honesty matrix tracking.

## 5. Archive JSON-L Write / Sharding
- Trigger: Nightly aggregate or promote to archive.
- Add:
  - `archive_shard_id`
  - `archive_version`: "archive-1.0.0"
  - `provenance_chain`: list of previous ids/stages
  - `nightly_aggregate_date`
- Frontmatter becomes part of shard manifest or sidecar .md.

## 6. GPS / Timeline Join / OTR Segmentation
- Trigger: valerie_out/gps_timeline/ processing or promote.
- Add:
  - `gps_segment_id`
  - `visit_id` or `semantic_segment`
  - `null_gps_rate` (for the segment)
  - `otr_tags`
  - Links to related GPS visits or raw chunks.
- Critical for Timeline drop/ and null-GPS reporting.

## 7. Memory Projection (Letta / Zep / Neo4j / Obsidian / Vector Index)
- Trigger: After promote or on-demand projection.
- Add:
  - `projected_to`: ["letta", "zep", "vector-usearch"]
  - `vector_id`: link to embedding
  - `projection_date`
  - `query_count` or usage stats (for re-embed policy)
- Valerie Archivist tracks which shards are projected where.

## 8. Quarantine / Promote Gate
- Trigger: Manual or automated review.
- Add:
  - `final_status`: promoted | quarantined | archived
  - `reviewer`: "valerie" | "human"
  - `review_notes`
  - `promote_date`

## Overall Pattern
- **Merge Strategy** (Approach 1): Never lose history. Each stage appends fields or updates `modified`, `status`, `provenance_chain`. `id` and early fields stay immutable.
- **Unique ID Chain**: `parent_file_id` → `chunk_id` → `stage_id` → `archive_shard_id` → `gps_segment_id`. Enables full lineage queries.
- **Valerie Ownership**: Risk Officer defines which fields are mandatory at each gate. Archivist maintains templates and enforces via linter/scripts.
- **Human + Machine**: Obsidian sees rich linked notes with tags/backlinks. Memory layers parse the same YAML for structured metadata + embeddings.