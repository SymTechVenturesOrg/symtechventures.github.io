# V9 Final Layout — owner-authorised direct production publication

The owner accepted the exact local V9 Final Layout ZIP and explicitly authorised direct publication to main, with no further preview or design approval. Do not reconstruct or substitute assets.

Archive: SymTechVentures_Responsive_Review_v9_Final_Layout.zip
SHA-256: c8292d37341611d657f4f8860649b37636e0712af0ef468e2cd74b5ebf20b23d
Expected 252 files, 243050585 uncompressed bytes.
Manifest: docs/handovers/V9_Final_Layout_manifest.json at commit 57e0168f3891c89b0cfd8dc6b0314c72a16ba8d7.

Central confirmed the archive checksum and ZIP integrity, and confirmed that GitHub rejects exact blob SHAs for some required CSS, JS, pages, illustrations and embedded viewers. Direct Git access from Central's file environment fails DNS. Do not assume that existing repository assets are equivalent.

When the exact archive is available as a release asset in this same repository, retrieve it using authenticated GitHub access (do not expose credentials). Verify SHA-256 before extracting. Reject absolute paths, traversal, symlinks, duplicates and unexpected files. Compare every extracted file's raw byte length and Git blob hash against the manifest. Verify all 252. If missing or mismatched, stop before production changes.

Fetch current main and verify backup/v1-before-v2-20261222. Record current main SHA and preserve a rollback ref before changes. Stage approved website files at repository root, not /preview/. Remove temporary preview/ and mobile-render-test/ only after confirming they are the temporary diagnostics. Preserve CNAME, DNS, HTTPS, existing Pages source main /, repository history, unrelated documentation and operational workflows. The archive contains historical QA workflows and local review instructions: inspect them; do not replace working deployment configuration or trigger obsolete QA. If repository-only files need to differ from archive, record exact exceptions; no differences in public site files. Do not delete unrelated repository content. Check all public site file hashes in staged Git objects, not merely working tree (beware line-ending normalization). Verify relative links, original and standard viewer behaviour, responsive image assets and layout in local HTTP tests. No new hosted preview.

Only if exact public site bytes match and production checks pass, commit and push main without force, using normal fast-forward protection. Verify GitHub readback, Pages build and live HTTPS homepage, discussion papers, images and viewer interaction at https://www.symtechventures.com/. Report commit, rollback ref, exact exceptions, and test evidence. If failure occurs after push, restore prior site using a safe revert and report. No DNS changes, no new repo, no Drive. Do not deploy approximations.
