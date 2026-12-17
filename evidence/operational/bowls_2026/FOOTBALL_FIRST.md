# Bowl singles pilot • December 16, 2026

The user wants a pick and a tolerable points range at the counter. This is a prospective analyst companion to the official Hot Sheet through January 25. No change to production qualification, ranking authority, model weights, tasks, receipts, tickets or cash. Only Monitor can change an official decision. A card must identify an official PASS even when showing a separate analyst lean.

## At each substantive review

1. Run the existing six-side screen. Before evaluating the price, record the preferred side, forecast, matchup reasoning, a credible adverse scenario, key number and worst defensible line. Keep any stricter recorded limit. No automatic padding. If evidence is incomplete, name the missing item and show RECHECK. Never substitute an attractive price for weak football evidence.
2. Copy the row schema in TRIP_B_20261216_1916CT_WINDOWS.json into a new dated snapshot. Match both teams, game ID and kickoff. Use the earliest deadline. Set cleared true only after current football, personnel, source and duplicate/exposure checks. Set blocked true for any veto. Preserve mandatory price floors as hard_floor. The reference is the old comparison price, never a substitute for a binding floor.
3. Run `python scripts/cfb_bowl_windows.py SNAPSHOT.json ISO_TIME_WITH_ZONE` or apply the same table directly where Python is unavailable. Save both results together with the original inputs, reasons, quote source and time. Read back the new file. Never overwrite the prior snapshot. Refresh after 15 minutes or earlier on news. Validate the actual local offer before use.
4. Signed spreads and unders require line >= limit. Overs require line <= limit. Equality counts. Outside means pass. For points singles only, an increase up to 1.25 percentage points in no-push break-even cost versus reference is advisory. Above that, recheck value and keep the point window visible. This provisional tolerance accommodates −110 to −115. It is not a probability forecast or a calibrated edge. Moneylines and combined tickets retain strict prices. No expired, blocked or unverified ticket clears.
5. Print the trip date and betting hours once. Show the pick, kickoff CT, current number, worst number in words and IN WINDOW / RECHECK / PASS. Keep ordinary juice small. Put any material warning next to the pick. Separate entertainment. IN WINDOW describes terms only and gives no execution authority.

## Review and recovery

At the first trip review after weekly finals, compare first timely observations per game, market and side against verified finals and closing lines. Record wins, losses, pushes and flat-unit return at observed odds for each rule and the incremental price-only subset. Separate gaps, stale inputs, missed windows and hypothetical results from actual tickets. Capture proposed adjustments for the next review. Never train on slips. Defer broad replay, calibration and permanent promotion to offseason review.

Trip B baseline at 19:16 CT used six matched CBS games, seven selected comparisons, five rechecks and two passes. Zero cleared on price alone. Cincinnati +16.5 at −112 clears the +14.5 points threshold but needs personnel review. Boise +19 fails +20. No retrospective change. Unit suite covers 22 cases plus attribution and duplicates. Scheduled adoption and long-run returns remain unverified.

Rollback anchor 9433d6ec904e024b08cfe4446f44f8557b585f98. Restore the v2.1 reader paragraphs only from TRIP_PLAN.md blob 34ea615beddbfd5ae6c5c94d57e1b55c9238ec36 in a forward commit, preserving later work. Retire the helper from use, retain snapshots and record supersession in the next Recovery Index. No branch reset or ledger rewrite.
