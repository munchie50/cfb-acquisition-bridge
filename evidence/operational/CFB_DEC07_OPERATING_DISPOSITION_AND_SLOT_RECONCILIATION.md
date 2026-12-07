# Dec. 7 operating disposition and scheduled slot reconciliation

Manual continuation CFB_OPERATIONS_20261207T194501Z_MANUAL_DEC07. Opening authenticated main a6175a6e8971c048378c0b516098546c5377728f. Reviewed current v1.316 bbedd912eebfd644fde4e2324f752457cceae058 and complete main Git tree. No later accepted v1.317, Week 15 approval, selector registry, or Week 15 compiler on this main. The approved Week 14 history remains selected. Week 14 Weekly QA is complete at a6175a6e; this record does not repeat it. Consumer preflight passed 572 bindings on the exact candidate tree and merged main preserved those blobs. This supersedes the consumer-preflight hold in 648ec619/61d10af1.

## Manual Health reconciliation

| Task | Scheduled UTC | Scheduler run ID | Delivery state | Authenticated receipt or gap |
|---|---|---|---|---|
| CFB Market Monitor Rebuilt | 2026-12-07T19:00:00Z | 723b016b-9d58-8321-9320-55eaf17cb82e | completed | [e90d1fb4](https://github.com/munchie50/cfb-acquisition-bridge/commit/e90d1fb4) |
| CFB Market Monitor Rebuilt | 2026-12-07T13:00:00Z | fd9c54ab-4e64-832f-8aa4-e1da66979df3 | completed | Unrecovered |
| CFB Market Monitor Rebuilt | 2026-12-06T19:00:00Z | 4c7145c0-9334-832f-baa6-ccb6e6eca825 | completed | No startup record recovered; Health reports read-only startup |
| CFB Market Monitor Rebuilt | 2026-12-06T13:00:00Z | 0f19f311-9548-8329-b565-a2bb8048d5fe | completed | [0a93868e, 07 CT](https://github.com/munchie50/cfb-acquisition-bridge/commit/0a93868e) |
| CFB Market Monitor Rebuilt | 2026-12-05T19:00:00Z | 1e9884b0-c100-8329-9926-42e20ca9e8f8 | completed | [14abb695](https://github.com/munchie50/cfb-acquisition-bridge/commit/14abb695) |
| CFB Market Monitor Rebuilt | 2026-12-05T13:00:00Z | 4fb80cd1-5704-8323-8e42-65814537e2a0 | completed | Unrecovered |
| CFB Market Monitor Rebuilt | 2026-12-04T19:00:00Z | a3aaf7cd-4d4c-8323-815a-10541c8102e2 | completed | [5e9dc8cd](https://github.com/munchie50/cfb-acquisition-bridge/commit/5e9dc8cd) |
| CFB Market Monitor Rebuilt | 2026-12-04T13:00:00Z | e6291e2c-3e24-8331-899a-3875983a3dbf | completed | Unrecovered |
| CFB Market Monitor Rebuilt | 2026-12-03T19:00:00Z | f8ba03ba-7a18-8331-b7e5-5107ac884fb6 | completed | [5978034a](https://github.com/munchie50/cfb-acquisition-bridge/commit/5978034a) |
| CFB Market Monitor Rebuilt | 2026-12-03T13:00:00Z | 6cdc7452-9354-832b-8177-da481277c16c | completed | [84ec5b02](https://github.com/munchie50/cfb-acquisition-bridge/commit/84ec5b02) |
| CFB Market Monitor Rebuilt | 2026-12-02T19:00:00Z | e889fd51-6680-832b-a933-b754a48b07e0 | completed | [1f536344](https://github.com/munchie50/cfb-acquisition-bridge/commit/1f536344) |
| CFB Market Monitor Rebuilt | 2026-12-02T13:00:00Z | cdb1e948-470c-8325-ba04-660071117461 | completed | [b0ef27f3](https://github.com/munchie50/cfb-acquisition-bridge/commit/b0ef27f3) |
| CFB Market Monitor Rebuilt | 2026-12-01T19:00:00Z | a16b85dc-6cc4-8325-9443-53a09bbe73be | completed | Unrecovered |
| CFB Market Monitor Rebuilt | 2026-12-01T13:00:00Z | 8a2328aa-f0a8-8333-ac72-65758f071632 | completed | [1213d5e4](https://github.com/munchie50/cfb-acquisition-bridge/commit/1213d5e4) |
| CFB Market Monitor Rebuilt | 2026-11-30T19:00:00Z | 325a5b5a-28c0-8321-a746-5eab1a75f026 | completed | [Startup](../run_receipts/CFB_MARKET_MONITOR_20261130T190442008Z_13CT_AUTO11_RUN_STARTED.md) |
| CFB Market Monitor Rebuilt | 2026-11-30T13:00:00Z | c83544d0-d8e4-832f-83b3-1802d027a0eb | completed | [Startup and linked RUN_INCOMPLETE closure](../run_receipts/CFB_MARKET_MONITOR_20261130_07CT_AUTO11_RUN_CLOSURE.md) |
| CFB Engine Health Rebuilt | 2026-12-06T22:30:00Z | dbb6e238-74b4-832f-99e9-e7bd16675278 | completed | [e8682028](https://github.com/munchie50/cfb-acquisition-bridge/commit/e8682028) |
| CFB Engine Health Rebuilt | 2026-12-05T22:30:00Z | f48b12ae-2894-8329-b42f-ca4f5b9ebea5 | completed | [bab75644](https://github.com/munchie50/cfb-acquisition-bridge/commit/bab75644) |
| CFB Engine Health Rebuilt | 2026-12-04T22:30:00Z | 5250f189-d928-8323-a53b-9f80d180657a | completed | Unrecovered |
| CFB Engine Health Rebuilt | 2026-12-03T22:30:00Z | d4eb760d-6258-8331-94e3-c114ea4c5904 | completed | Unrecovered |
| CFB Engine Health Rebuilt | 2026-12-02T22:30:00Z | ec1d7e6b-3140-832b-864c-56e0fbdd0b11 | completed | [150d9ca7](https://github.com/munchie50/cfb-acquisition-bridge/commit/150d9ca7) |
| CFB Engine Health Rebuilt | 2026-12-01T22:30:00Z | 143b004b-a4c0-8325-a71f-8ceb28818d52 | completed | [3d006021](https://github.com/munchie50/cfb-acquisition-bridge/commit/3d006021) |
| CFB Engine Health Rebuilt | 2026-11-30T22:30:00Z | 5d65dcba-7f8c-8321-9d8b-d4b3309e25f2 | completed | Unrecovered |
| CFB Evening Availability Rebuilt | 2026-12-05T01:30:00Z | 850ce544-c570-8328-9e3c-807b78e3fdbc | completed | [8403c9d4](https://github.com/munchie50/cfb-acquisition-bridge/commit/8403c9d4) |
| CFB Evening Availability Rebuilt | 2026-12-04T01:30:00Z | a8231300-5104-8322-9cd7-1e7b4a0344ed | completed | [08b68be2](https://github.com/munchie50/cfb-acquisition-bridge/commit/08b68be2) |
| CFB Evening Availability Rebuilt | 2026-12-03T01:30:00Z | 76c508f3-6550-8330-ad41-0d1fd0069469 | completed | [6fc33381](https://github.com/munchie50/cfb-acquisition-bridge/commit/6fc33381) |
| CFB Weekly Engine QA Rebuilt | 2026-12-06T15:00:00Z | 62de5840-5578-832d-aed8-b7be5be673c6 | completed | [eb8ec95c](https://github.com/munchie50/cfb-acquisition-bridge/commit/eb8ec95c) |
| CFB Weekly Engine QA Rebuilt | 2026-12-05T15:00:00Z | 860769da-7698-8327-bebb-9c8db4a7b45b | completed | [d4cfd9b5](https://github.com/munchie50/cfb-acquisition-bridge/commit/d4cfd9b5) |

Correction: Dec. 6 startup 0a93868e blob e24514da3be9d06bac648a92192b40a9390f1986 belongs to the 07 CT slot. A closure for that slot was not recovered. The 13 CT slot was separately reported incomplete by Health and has no matched startup receipt. Nov. 30 07 CT RUN_INCOMPLETE closure blob 88ee7edd8adc4dbc6258961df9e799483d6c1dd8 and Nov. 30 13 CT startup blob 61fcdc360a6f6e24b89f20f3583e696fbe467197 were recovered from main. Earlier receipt gaps in the table remain unrecovered. The connector exposes historical delivery entries and the latest result; it does not provide exact older result bodies here. The complete main tree contains no new scheduled downstream or terminal artifacts for the listed startup-only slots. Manual Dec. 1 Monitor, Health and follow-up closures remain separately attributable at c2df1d8c, 27c9f0bc, and 6ba5c2bc. No historical coverage watermark advanced.

## Manual Evening and Monitor handoff

Week 14 action windows are elapsed. The prior manual reconciliation records the evidence gaps for each of the eight modeled games. No later historical action or placement time is inferred. Current prospective watch: Navy @ Army, CBS-50028953, Sat. Dec. 12 14:00 CT at MetLife, sole observed Week 15 FBS fixture. Candidate is retained at 9f1bc832 with CBS schedule, identity and market observation. Draft handoff scope if authorized: confirm pregame data and approved prospective lineage for the neutral-site identity, check availability and weather, qualify matched named-book quotations, and set a practical decision cutoff before publishing. Approval, active collection profile, lineage, compiler and a decision cutoff are still missing. The current state is ACTIVATION HOLD, no authorized decision deadline and no eligible publication. Kickoff is a schedule fact, not a decision cutoff.

Tested the existing collector profile function at the actual clock using its verified source from the Week 14 QA archive, which matches current main: it exited 2 with `NO_ACCEPTED_COLLECTION_PROFILE: no accepted collection profile at this clock; do not extend a prior week or infer a new frozen lineage`. The hard-coded Week 14 profile ended Dec. 7 at 00:00 CT. Do not collect or publish under an expired profile. Retain the Dec. 1 Week 14 Hot Sheet as the selected historical publication.

## Natural Monitor boundary

Latest actual Monitor 723b016b-9d58-8321-9320-55eaf17cb82e verified startup and independent readback, then omitted authority and all downstream calls. The same authenticated authority read succeeded manually, and the local collector fails closed at the separate Week 15 profile gate. The live prompt already requires the omitted next dispatch. This evidence does not identify a safe code or prompt correction for the no-dispatch failure. Do not alter cadence, weekly prompt content, or use DNS. No active Monitor invocation was present. Next existing slots CT: Monitor 2026-12-08T07:00:00-06:00; Health 2026-12-07T16:30:00-06:00; Evening 2026-12-09T19:30:00-06:00; Weekly QA 2026-12-12T09:00:00-06:00. Natural output-to-closure proof remains open.
