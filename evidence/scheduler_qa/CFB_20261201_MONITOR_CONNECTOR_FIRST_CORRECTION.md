# Market Monitor connector-first correction

Live prompt readback verified at revision 2026-12-01T23:26:15.775812Z. Exact original rollback at 760fb533553de8fb031deb692b31221defaef3b8. Schedule, task identity, environment, conversation and next slot verified unchanged.

The prior repair selected default HTTPS Git based on October natural success and a successful Work Mode replay. This carried an unverified runtime assumption into scheduled production despite the Nov. 13 DNS failure. Dec. 1 07 CT startup 1213d5e4 verified the helper then Git exited 128 on github.com DNS. The connector fallback was not attempted. Dec. 1 13 CT a16b85dc-6cc4-8325-9443-53a09bbe73be stopped at discovery before the first authenticated read, so that outcome does not exercise either route. Original findings at 0ca7b312.

Prompt now uses authenticated connector exact-index/blob first and requires a verified local checkout or digest- and pin-checked local bundle for full ancestry. No scheduled direct HTTPS clone or shell DNS probe. Independent source handling continues where eligible. Work Mode independently replayed v1.315 consumer preflight on 6ba5c2bc, 569 pointers, index blob f91f6728be2492cb87cf91c5002a53ab9beaaea3. Scheduled transport, runtime and completion are pending natural proof at Dec. 2 07 CT. No model or decision changes.
