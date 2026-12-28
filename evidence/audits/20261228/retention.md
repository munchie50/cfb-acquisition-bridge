# Retention, expiry and recovery

## Immediate risk

The v1.193 corrected fit authority explicitly supersedes v1.184. Its required v1.183 fit ZIP **10895838069** returned HTTP 404 on direct artifact retrieval on Dec 28. It was absent from the Actions artifact catalog. All ten recent failed Tuesday and fallback jobs fetched it successfully before reaching the population guard. This is a different, newer risk. Twelve workflow definitions contain this ID, including the Tuesday producer. A future run can stop earlier. The Dec 22 quarterfinal reproduction instructions also use this dependency. No scheduled replay was initiated.

The accepted ZIP SHA-256 begins 3a2cabfcd37e. The selected coefficients and scaling hashes begin bf15ce41180b and 68fb5193ccb8. Use full strings in evidence/CFB_ENGINE_PHASE4_CHALLENGER_B_CORRECTED_FIT_AUTHORITY_v1_193.md. No matching fit ZIP was found in available matching scratch files or title searches. None of the three exact identities appeared among inspected current artifact members. No GitHub Releases were listed. This does not prove permanent loss. Locate an independently retained authorized original and verify its archive and member identities before using it. A new fit, the subsequent team-side substrate, and the Oct 6 refresh archive cannot replace the accepted fit. Preserve the existing fail-closed outcome. Require exact historical replay and independent acceptance before any recovery route changes.

## Saved evidence

The initial [Actions catalog](artifacts.tsv) lists 163 unique archives at 1,358,551,910 bytes. Each row binds the source run, source commit, expected size, published SHA-256 and expiry timestamp. [Archive inspection](archives.py) validated 159 exact ZIPs against published size, digest and member CRC. [Member ledger](artifact_members.tsv) covers all 818 files in those ZIPs, 748 unique byte identities, including 314 JSON parses. Uncompressed logical volume was 1,657,170,342 bytes and distinct member bytes 1,283,959,978. Repeated bytes do not measure download waste or billable resources. The audit did not execute remote code or deserialize R model objects.

The four unavailable IDs from the original list are 17470885219, 17468809097, 17469008838 and 17469712679. They belonged to Dec 21 collection/preflight runs 50875144395 and 50876174079. They returned 404 around listed expiry, despite appearing in the initial catalog. Preserve the metadata and the corresponding requests, retries and logs. Timing is consistent with expiry, not proof of the server's exact deletion mechanism. The historical Week 13 QA artifact 14771817242 also returned 404 and lies outside this denominator. Missing evidence stays visible.

Four private recovery ZIPs preserve 158 of the verified originals byte for byte. The 159th, 11423386216, already had a separately retained exact copy named CFB_20261006_REFRESH_11423386216.zip, checked against the GitHub digest. No source data from these archives was published to this audit branch. Each private package contains manifest.tsv with original source identities. Verify the package digest below, select the numeric ZIP and verify it independently against artifacts.tsv before inspection. A path string or a matching filename is insufficient.

Package, archive count, bytes and SHA-256

~~~
CFB_20261228_Evidence_01.zip 123 339528576 14ea8424280f921cb6d0953cce7c90870e7a808040966bb15e12c1629028691c
CFB_20261228_Evidence_02.zip 10 387623626 3e33cd3aa90418e605c45a5738775258856d3bba114291dbc410f0ec2d7ce8d7
CFB_20261228_Evidence_03.zip 7 325206009 247c380c22386bb197ca0bb2a051aca1e9cda2c9ad0c22d29d56afb0c9dc72b1
CFB_20261228_Evidence_04.zip 18 266497468 42cf2f714c9ea263dbf265a41535d216481f16c5e755914dcc28d183a1436c59
~~~

The ten tracked containers are accounted for in [members.tsv](members.tsv), including a 38,519-byte Git bundle fixture whose decoded SHA-256 begins 53019c15. Git bundle verify confirmed full history at 243507b45ff27a88287539b500dc5b85aa87d32e, 15 commits, 75 reachable objects, one file at its tip. Keep this as a Health transport fixture, separate from production history. One embedded PNG passed image validation. Gzip and ZIP members passed decompression or CRC. These are integrity and catalog inspections, not full semantic validation of each record.

## Preservation policy for future changes

1. Keep one recoverable immutable copy per exact byte identity and a separate occurrence record per observation, timestamp, commit, role, source, repair and state. Keep negative tests, failed attempts, manual rescues and disputed values even when identical to later records. Retain both directions of every supersession and membership. Never purge uncertain evidence.
2. Store original forecasts, exclusions, input and model versions, market captures, changed offers, deadlines, decisions including PASS, rendered versions, availability evidence and earliest delivery clocks separately from outcomes, actions taken and payments. Retain placement and live status in the private execution domain. Never use slips as training, model input or proof a recommendation existed.
3. At existing QA sessions, prioritize expiry before the next session, use the original immutable ZIP when identity matters and keep private material private. Record unknowns for missing archive, result, payment or clock. Maintain attribution, forecast and decision cohorts separately. Dated capture, eligibility and expiry must still be checked on use.
4. Before retiring any production dependency, restore a normal and an interrupted run with a second reader. Require the exact raw inputs, forecast strings, ordered source identities, deadline states, exclusions, publication, graded rows and cash-event types. Check counts, hash failures, altered price or new source and rollback. If restoration or adverse-case behavior disagrees, retain the original live path and flag the specific gap.
