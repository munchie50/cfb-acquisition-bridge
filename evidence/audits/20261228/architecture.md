# Architecture and dependency map

The primary source is main b6bb45ad00ada68cdfc922ebb4b0d2ded2c9af7e on Dec 28, 2026. [Reconciliation](current.md) explains the immutable baseline and the 20 changed files. The map is a diagram of responsibilities and validated interfaces. It does not certify delivery for every invocation.

~~~mermaid
flowchart TD
  G["Accepted contracts and recovery index"] --> A["Resolve dates, source identities and eligibility"]
  A --> B["Schedule and play-by-play preflight"]
  B --> C{"Qualified new targets?"}
  C -->|Yes| D["Frozen fit and S0 producer"]
  C -->|No| E["Explicit no-op or evidence gap"]
  D --> F["Independent acceptance and freeze"]
  D --> Z["Isolated challenger comparison"]
  F --> M["Market Monitor"]
  A --> M
  T["Scheduled start and role receipt"] --> W["Collection and research workers"]
  W --> M
  V["Evening observations"] --> M
  M --> R{"Fresh terms, deadlines and binding?"}
  R -->|Changed| X["New capture and affected review"]
  X --> R
  R -->|Verified| P["Publish ledgers, sheet and companion"]
  P --> K["Independent readback and closure"]
  K --> H["Health and delivery audit"]
  K --> J["Reader and trip snapshots"]
  I["Independent bowl research"] --> J
  J --> L["User execution evidence"]
  L --> U["Execution and money ledgers"]
  O["Official outcomes and market history"] --> Q["Weekly QA and learning"]
  O --> U
  P --> Q
  U --> S["Separate execution evaluation"]
  H --> Q
  Q --> Y["Evidence for future decisions"]
~~~

A verified acquisition can support a review without authorizing a recommendation. No learning edge automatically changes production. The independent desk cannot substitute for Monitor publication. Evening supplies observations and follows the Monitor handoff. A ticket does not supply inputs to the model.

## Forward flow and reverse verification

| Boundary | Producer and product | Consumer and reverse check | Significant fault or cost |
|---|---|---|---|
| Governance and scope | v5 promotion, core v1.132/133, v5.1 A/C, v5.2 D/E/F, v5.3 and v5.4 including Dec 27, publication, persistence, learning and closure contracts | Resolve most recent approved selectors with the versioned reader. Follow inherited scope, immutable blobs and supersession. v6 remains test-only except accepted amendments. | 618 direct pointers omit inherited rules and runtime dependencies. The latest heading can lag the actual checkpoint. |
| Source and normalization | Monday readiness and Tuesday freeze use sportsdataverse historical schedule and play-by-play. CBS supplies the monitored market board. Official finals, CBS identities, news and availability evidence have distinct roles. | Bind cutoff and directed event ID before normalization. Require complete board, aliases with independent support, both teams and recorded timestamp. | Do not treat a repeated hostname or a UI asset as a fresh acquisition. Reject uncertain home-away or abbreviated identity. |
| Forecast and prediction | Tuesday future-target gate, phase4 v1.246 S0, v4 context and separately accepted projections | Read back target set, excluded set, original numerical strings, cutoff and independent validation. Keep FIRST_FROZEN, refresh, postseason S0 and experimental cohorts separate. | Fit retrieval now at risk. Empty frames fail before prediction. A fallback dispatch has its own child result. |
| Production and research | Existing ChatGPT role start, GitHub collection or role job, saved review input, source work and assessment | Join scheduler ID, scheduled clock, role, initial receipt, source blob, review, request number and original start separately from restarts. | A complete scheduler record or a successful research job can coexist with no usable decision. |
| Market and delivery | Monitor controller and reviewed publication worker, dated CBS captures, full-screen analysis and explicit PASS or conditional terms | Trace the same cycle back through both ledgers, full sources, terms, six sides, price limits, expiry, prior exclusions and unresolved clocks. | Changing offers must invalidate affected recommendations, linked legs, rankings and cutoffs. Do not reuse a decision merely because it repeated. |
| Reader | Selected sheet, companion, trip-specific frozen JSON and rendered views | Trace each displayed leg back to an offer and a selection. Compare price, points, clock, selection, restriction, linked expiry, overlap and reason for omission. | Grader and renderers disagree on offer identity, labels and counting populations. |
| Execution | Confirmed evidence, append-only execution and money ledgers, controlled ticket-only verifier | Join a ticket once, legs separately, incoming funds separately. Reconcile open cost, proceeds awaiting collection, operator settlement and collection independently. | A prose-only parlay evades a table-only reader. A live ticket must stay outside pregame evaluation. |
| Outcomes and learning | Weekly result workers and historical scorecards, missing identity and eligibility logs | Rejoin scheduled fixture and immutable prediction before scoring, include unbet opportunities, compare equal cohorts and isolate late evidence. | Repeated arithmetic, partial admission and summary context lag. Unresolved grading stays visible. |
| Persistence and recovery | Immutable one-parent writes, prior controls and role receivers, independent output readback before separate closure | Start from exact head and eligible index, verify all current dependencies, then trace original candidate, selected reader and closure. Use ledger prefixes only if full hashes agree. | Ambiguity after interruption, mislabeled manual delivery, evidence expiry. A new job is unnecessary. |

Use [workflow configuration](workflows.tsv) and [service state](workflow_state.tsv) together. All 130 definitions returned active. Five have cron triggers. Declared eligibility is distinct from a triggered, successful or useful run. The five enabled ChatGPT tasks are a separate system, four core roles plus the temporary bowl desk. The other 20 returned definitions are inactive. There are no audit schedules.

## Reading the inventory

- [Current tree](current_tree.tsv) gives stable ID, path, mode, Git object, bytes, current selector membership and change status. [Review ledger](review.tsv) maps each ID to its family inspection, targeted review status and incoming/outgoing counts. A family pass is not a manual reading of every line. The underlying Git paths remain the original evidence.
- The 5,176 original paths have overlapping registers. There are [2,099 receipts](receipts.tsv), [1,325 operational records](operational.tsv), [568 scheduler records](scheduler.tsv), [637 governance and audit records](governance.tsv), [164 current-index versions](index_history.tsv), [273 code files](code.tsv) and [130 workflows](workflows.tsv). These cover 5,174 distinct IDs. Two root documents are inspected directly. The [afternoon delta](live_changes.tsv) contributes 18 new files and two amended bodies. The 443 original targeted source entries after deduplication are additional depth evidence. They are not the denominator for file inspection.
- [Path graph](path_graph.zip) and [changes](delta_graph.zip) hold path mentions by direction and resolution. Read sources forward and filter targets for consumers. For current analysis replace sources 1039 and 1583 and add the new IDs. Across 5,194 paths there are 99,942 distinct directed pairs, 100,357 groups when resolution method is counted, and 396,180 occurrences. These include documentation, self-reference and mentions in evidence. They are not all executable dependencies. 1,377 paths have no incoming literal reference. They are retained.
- [Bindings](binding_graph.zip), [object identities](object_graph.zip) and [remote references](remote_graph.zip) record recognized source pins, identity strings and URL mentions. URLs are grouped by host and exact matched-string digest. The current extraction contains 207,295 URL occurrences. Quoted URLs, page assets, templates, links and raw capture contents can inflate the count. The active source list cannot be inferred from counts alone. Raw strings remain at the cited object. [Task references](task_references.tsv) provide the external prompt edges.
- [Import review](import_review.tsv) and [components](cycles.tsv) show two cyclic Python import groups of 14 and two modules with local imports included. None is a cycle in the direct module-root import subset. The large all-mention component mixes historical and live paths. Preserve deferred imports pending smoke tests. A cyclic mention is not proof of recursive execution.
- [Candidate queue](reference_queue.tsv) classifies all 6,656 unbound source/literal groups. It includes 3,826 remote-looking strings, 652 workflow paths, 210 runtime paths, 159 possible archive members, 145 repository-like strings, 117 globs, 48 ambiguous basenames, 186 fragments, 46 language tokens and 1,267 unresolved literals. Only one repository-like entry originated in a non-test scripts file, the branch-restricted Health replay. [Patterns](patterns.tsv) identify 88 template groups in the initial scan. Forty-one have no simple wildcard match. A generated future pathname may be valid. [Link review](link_review.tsv) explains all 32 apparent exceptions among 1,224 grouped local Markdown links. Range existence does not establish that its meaning survived edits.
- Freeze original observed bytes and qualified source clocks. The scan handles recognizable literal file extensions, adjacent path/identity fields, AST imports, syntactic templates and ordinary Markdown. It cannot enumerate arbitrary executed code paths, branch-only effects, dynamic evaluation, all prose references or actual external requests. [Resolver](resolve.py), [triage](triage.py), [assembly](assemble.py) and [change replay](delta.py) are read-only with respect to production. Work in scratch using src for the original pin, now for the later pin and out for the audit package. The scanners require Python, PyYAML, SciPy and Pillow. The separate code replays have their own dependencies.

## Costs that should not be confused

There are 5,180 distinct Git blobs among the 5,194 paths. The 14 additional occurrences total 362,285 logical bytes. Git already addresses identical objects by content. Actual packing, network and billing costs differ. The historical current-index family occupies 107,007,717 bytes on the initial tree. Fifty-nine versions have multiple explicit navigation blocks, including 145 in v1.245. That is accumulated audit history, not active transfer on every run. v1.400 is 361,167 bytes and embeds the prior 178,769-byte document. A future view can expose only the current selector and previous object ID after equivalent reader tests. Do not truncate older files or invalidate their clocks.
