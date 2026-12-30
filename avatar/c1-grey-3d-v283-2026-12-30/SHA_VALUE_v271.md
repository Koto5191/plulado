# SHA256 value recomputation audit v271 (priority464)

Scope: v258-v270. For every file listed in each version's `SHA256SUMS.txt`, the SHA256 was recomputed from the actual file in the sibling folder and compared with the manifest value, file by file. Results are recorded in `priority464-sha-value.csv` (version, file, expected, actual, result). Mismatch, missing, unreadable, and malformed lines are recorded as separate result values; unreadable is never counted as match.

Result: 6,682 entries total, all match. Per version: v258 490, v259 494, v260 498, v261 502, v262 506, v263 510, v264 514, v265 518, v266 522, v267 526, v268 530, v269 534, v270 538. Mismatch 0, missing 0, unreadable 0, malformed 0.

Limits: this confirms each listed file's content matches its manifest hash. It does not confirm shape/classifier correctness, OBJ byte identity with v152 beyond the hash chain in these manifests, A04 individual confirmation, A06 label correctness, A13 resolution, or formal adoption. Past files were read-only; no SHA256SUMS regeneration, no document correction, no automatic repair. This submission folder alone does not contain the past version folders.
