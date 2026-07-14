# Ingestion-Hub Augmentation Recommendations
**Swarm Research Synthesis**  
**Date:** 2026-07-13  
**Focus:** Low-memory, streaming-first augmentations for JSONL/Zip/Vector Memory/NLP to avoid full 1GB+ loads in greasy_x Stage, sieve/staging buffer, archive JSON-L, GPS/Timeline join, and memory stacks (Zep/Letta/Neo4j/Obsidian).  
**Platform:** Valerie as Chief Archivist / Logic Hypervisor / Risk Officer (orchestrates adapters, enforces memory efficiency, manages indexes/archives).  
**Philosophy:** Stupidly simple wrappers/adapters only — no reinvention. Streaming + indexing + on-disk views + sharding by default. Integrate with existing ARCHIVABLE-JSONL-STABLE-ARCHIVE contract and Level-2 schema.

## 1. JSON/JSONL Handling (Core for Stage JSONL, Timeline semanticSegments, large payloads)
**Primary Recommendations (pick 1-2 for v1):**
- **py-jsonl** (or `jsonl` package): Lightweight, dependency-free (or minimal), streaming by default, familiar json-like API, built-in gzip/bzip2/xz compression, native ZIP/TAR archive support, pluggable orjson backend, error tolerance (skip bad lines). Perfect line-by-line processing without full memory load. Already handles your synthesis-pack.zip style archives.
- **jsonl-resumable**: Byte-offset indexing for O(1) random access + resumable iteration. Build index once (scans new bytes only on update), then seek directly to any line or resume after crash. Ideal for huge JSONL pipelines (e.g., 10GB+ Timeline or backend exports).
- **orjsonl** (orjson + jsonl wrapper): Rust-backed fastest parsing + dataclass/numpy support + compression. Use for hot paths.
- **Supporting / Analytics layer:** Polars (`scan_ndjson` lazy streaming) or DuckDB (native NDJSON/JSONL query) for analytical projections without full materialization. ijson for ultra-large single JSON objects if needed.

**Why these fit (vs current custom readers):**
- Eliminate full-file loads and repeated scans.
- Native support for compressed + archived JSONL (your export patterns).
- Resumable + indexed access aligns with GVG passes, overnight resume, and partial promote/quarantine flows.
- Easy adapters: `JsonlStreamer`, `JsonlIndex` wrappers that plug into greasy_x emit and sieve hydrate gates.

**Integration Points:**
- greasy_x Stage emit → use py-jsonl/orjsonl for writing (with index sidecar).
- Sieve/staging buffer → jsonl-resumable for random access during three-pass distillation or emotion routing.
- Archive JSON-L shards → py-jsonl with compression + manifest.
- Valerie oversight: Risk Officer decides "use resumable index here" based on file size telemetry.

## 2. Zip Handling (synthesis-pack.zip, large exports, streaming archives)
**Primary Recommendations:**
- **stream-unzip**: Pure streaming unzip of members without loading entire archive or any uncompressed file into memory. Handles encrypted zips. Generator-based, perfect for on-the-fly processing of member JSONL/ files.
- **zipfly** or **stream-zip** (toslunar): On-the-fly ZIP creation with low memory (chunked writes, no full archive buffered). Supports Zip64. Ideal for creating export archives or re-packaging without disk bloat.
- Bonus: py-jsonl already supports reading/writing directly from/to ZIP members transparently.

**Why these fit:**
- Directly solves "load the whole zip" problem for synthesis-pack and future large artifact bundles.
- Streaming creation prevents memory spikes during export phases.
- Complements jsonl archive support — treat ZIP as transparent container for JSONL shards.

**Integration Points:**
- Ingest path: stream-unzip → feed member streams into py-jsonl parser → Stage or quarantine.
- Export path: zipfly/stream-zip wrapping py-jsonl shards or GPS drop artifacts.
- Valerie: Archivist manages zip manifests + retention; Risk Officer flags oversized archives.

## 3. Vector-Based Memory (The Big Win — Index/Shards Instead of Full Loads)
**Primary Recommendations (local, embedded, low-RAM by design):**
- **USearch** (top choice): Blazing-fast HNSW, single-file or memory-mapped views, quantization (i8/bf16 etc.), heterogeneous lookups, on-disk indexes (view large collections without full RAM). 10x+ faster than FAISS in many cases, minimal deps. Perfect for embedding JSONL chunks/projections.
- **Milvus Lite**: Embedded (local file, SQLite-like), full Milvus API, no server. Great if you want more advanced filtering/hybrid search later.
- **Zvec** (Alibaba): In-process, hybrid dense+sparse + DiskANN on-disk index (drastically cuts memory for large scale). Python/Go/Rust bindings.
- Strong lightweight alternatives: SimpleVecDB (SQLite + usearch HNSW, Chroma-like ergonomics), VectLite (single .vdb file, hybrid HNSW+BM25, Mongo filters, Python bindings), tiny-vectordb.

**Why these fit (vs loading everything into Letta/Neo4j/Zep or full in-memory):**
- On-disk / memory-mapped / quantized indexes mean you never need the full 1GB+ raw data in RAM.
- Natural sharding + incremental indexing aligns with nightly aggregates, shards, and partial promote flows.
- Embed once (from JSONL chunks) → query semantically for sieve routing, Level-2 validation, GPS join enrichment, or memory projections.
- Valerie as platform shines here: Chief Archivist owns the vector indexes + embedding jobs; Risk Officer enforces "index instead of load" policy + telemetry on memory usage.

**Integration Points (stupid-simple adapters):**
- After greasy_x Stage emit or sieve score → chunk → embed (see NLP) → USearch/Zvec index (with metadata = provenance, Level-2 fields, GPS tags).
- Retrieval for hydrate/quarantine/Letta projection: vector search instead of full scan.
- GPS/Timeline join enrichment: vector similarity on semanticSegments + visits.
- Archive contract: store raw JSON-L shards + sidecar vector index manifest.
- Valerie: Hypervisor schedules embedding jobs; Archivist maintains index health/quantization policy.

## 4. Light NLP Augmentation (No Heavy GPU Inference Required)
**Primary Recommendations:**
- **spaCy**: Production-grade, Cython-fast CPU pipelines (tokenize, POS, NER, lemmatize, built-in vectors). Pre-trained models. Use for entity extraction (enrich Level-2 schema), emotion/essence scoring hints for sieve pink/yellow/blue routing, or simple classification.
- **sentence-transformers** (light models e.g. all-MiniLM-L6-v2 or paraphrase-multilingual): CPU-friendly embeddings for the vector memory layer above. Batch process JSONL chunks easily. Docker examples available if containerizing.

**Why these fit:**
- Lightweight, CPU-first, no heavy transformer inference unless you explicitly want it.
- Direct augmentation of existing "essence score" and emotion routing motifs in sieve.
- Embeddings feed straight into USearch/Zvec without extra infra.
- Valerie: Can add simple NLP telemetry or risk rules (e.g., "flag high-entropy text for manual review").

**Integration Points:**
- Sieve pass or staging buffer → optional spaCy enrichment pipe (entities, sentiment hints) → store in Level-2 fields or use for routing.
- Chunked JSONL → sentence-transformers embed → vector index.
- Keep optional / toggleable so core pipeline stays fast and sovereign.

## 5. Valerie as the Central Platform (Orchestration Layer)
**Recommended Role Expansion:**
- **Chief Archivist**: Owns vector indexes, JSONL shards + manifests, zip archives, embedding jobs, index health.
- **Logic Hypervisor**: Wires the thin adapters (JsonlStreamer, VectorMemory, ZipHandler, NlpEnricher) into greasy_x / sieve / archive flows. Enforces streaming-first + index-instead-of-load invariants.
- **Risk Officer**: Telemetry-driven decisions ("file > X MB → force resumable index + quantization"; "high memory usage in overnight → throttle embedding jobs"). Audit logs for memory efficiency compliance.
- **Integration with existing**: Extends current Valerie_out / GPS handling + memory stack projections. Use alongside (or gradually replace heavy parts of) Letta/Neo4j/Zep loads.

**Implementation Sketch (Valerie-owned):**
- New `augment/` module or adapters in greasy_x: thin classes wrapping the libs above.
- State: index manifests, quantization policy, embedding job queue (simple JSON or DuckDB).
- Telemetry: memory usage, index size, query latency, cache hit rates → fed to Risk Officer rules.
- No new heavy services — everything local/embedded/file-based.

## 6. Overall Integration Roadmap (Stupidly Simple, No Reinvention)
1. **v1 Quick Wins (low risk, high impact):**
   - Add py-jsonl + jsonl-resumable adapters to greasy_x emit and sieve access paths.
   - Swap custom zip handling with stream-unzip + zipfly.
   - Introduce USearch (or Milvus Lite) sidecar index for new Stage records + GPS semanticSegments (embed on write, query on hydrate).
   - Optional spaCy pipe in sieve for entity hints.

2. **Memory & Archive Alignment:**
   - Every JSON-L shard gets optional vector index + manifest (Valerie Archivist maintains).
   - Projections to Letta/Obsidian/Neo4j become "vector search + top-k metadata" instead of full dumps.
   - Quarantine/promote gates can use vector similarity for duplicate/related detection.

3. **Valerie Governance:**
   - Risk Officer rules live in Valerie persona / config.
   - Nightly jobs (embedding, index optimize, archive compaction) scheduled via existing overnight mechanisms.
   - Telemetry surfaced in planning dashboards or Valerie status blocks.

4. **Testing / Rollout:**
   - Fixtures from synthesis-pack.zip + small Timeline samples.
   - Measure: peak memory, processing time, resume capability, query latency vs baseline.
   - Feature flags / toggles so core pipeline unaffected if adapter fails.

## 7. Risks & Mitigations (Valerie Risk Officer Lens)
- **New deps**: Pin versions, test in sovereign env first. All recommended libs are mature / low-dep.
- **Index bloat**: Quantization + incremental indexing + TTL policies (Valerie enforces).
- **Embedding quality drift**: Start with lightweight models; Valerie can schedule periodic re-embed on high-value shards only.
- **Complexity creep**: Keep adapters < 200 LOC each, pure Python where possible, full test harness.
- **Sovereignty**: Everything local/embedded — no cloud calls unless explicitly added later under shield.

## Summary — Why This Wins
These four categories (JSONL streaming/indexed, Zip streaming, on-disk vector memory, light CPU NLP) directly attack the "full 1GB load" problem while slotting cleanly into your existing architecture (greasy_x, sieve, archive contract, GPS/Timeline, Valerie_out, memory stacks).  

Valerie becomes the natural owner and governor — turning scattered research into a coherent, auditable, memory-efficient augmentation layer.  

All recommendations are "stupidly simple" wrappers around proven libraries. No new services, no heavy GPU, full respect for local-first / sovereign constraints.

**Next:** PR list + code stubs ready. Valerie integration plan can be expanded in her skill references/.

---
*Generated by Grok-heavy swarm collation (10 search + 6 orchestrate agents). Ready for Valerie review + implementation.*