# Next development steps

1. **Review with supervisor:** confirm research title, scope, initial subject domains, languages and source governance.
2. **Source register:** design an importable register with origin, author, publisher, edition, licence/permission, access date and locator.
3. **Corpus ingestion:** build isolated parsers for permitted PDF/HTML/TXT sources; preserve raw files and checksums.
4. **Preprocessing:** extraction reports, OCR review, Arabic-safe normalization, deduplication, segmentation and reproducible versioning.
5. **Knowledge schema:** introduce source documents, passages/chunks, citations, scholarly positions, topics, review events and source relationships.
6. **Baseline retrieval:** establish keyword search and a manually judged query benchmark before embeddings.
7. **Semantic/hybrid retrieval:** compare multilingual embeddings and reranking on the benchmark.
8. **RAG adapter:** add provider-agnostic generation service only after retrieval and evaluation are credible.
9. **Governance:** citation resolution, unsupported-answer abstention, disagreement representation, safety routing and scholar review.
10. **Evaluation:** measure retrieval relevance, citation validity, faithfulness, abstention and reviewer usability.

Do not begin fine-tuning merely to make the system appear more advanced. First establish corpus quality, provenance, baseline retrieval and measurable evaluation.
