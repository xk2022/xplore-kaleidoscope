# XKS-2026-0009 necessary evidence payload index

This is a source-preservation attachment, not a parallel Master or engineering report.
The single integrated report remains xplore-kaleidoscope/06_engineering/shared-module-inventory.md;
the existing Master and Issue #99 retain authority. Original batches keep their actual tested
Head, runtime artifacts, commands, failures and retests. This preservation adds no test execution,
formal QA/Security approval, DEV integration, release, or acceptance of any remaining risk.

manifest.json maps each historical source and SHA to its current same-owner Git payload. Duplicate
bytes reuse one payload; existing same-owner Git files are referenced and verified. Historical
absolute source/fixture paths inside original records are evidence, not a claim those paths exist
after recovery. Source receipts end in .source.txt to avoid test/config auto-discovery.

Raw UTF-8 payloads are byte-identical. Files with original CRLF/trailing whitespace use the
utf8-lines-v1 JSON container rather than trimming evidence or weakening git diff --check.
Decode only as data: ''.join(container['lines']).encode('utf-8'). Verify length and SHA-256 against
originalBytes/originalSha256 before inspecting or recovering the original XML/CSV/Patch.
The manifest records stored and original hashes separately; security checks inspect original bytes.
No automatic execution, network request or extraction path is encoded by this data container.

Secrets, runtime env/state/keys/databases, raw private logs, screenshots, caches/node_modules,
executable JARs, full legacy BASE implementation and unverified third-party disassembly are excluded.
Public GitHub Advisory Database records are attributed to github/advisory-database under its
published CC-BY-4.0 license where copied (Identity attribution/). Original upstream IDs/source links
remain in the unchanged metadata. This does not clear dependency/product legal or security gates.

The four authorized workbranches preserve source history when safe Push conditions are established.
Do not substitute a local file/hash or this index for actual remote Commit/Tree/file readback.
Only after remote readback may the corresponding persistence result be marked saved. Safe save,
DEV integration and release remain separate decisions; no stopped role/tool exception is restored.
