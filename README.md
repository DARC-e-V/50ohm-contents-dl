# FR learning-material review

This branch contains the FR generator inputs exported from the Swiss
canonical content. Edit `contents/sections/<section-ident>.md` through the review
site. Questions and generated media are supporting inputs, not question-review
targets. The canonical repository remains authoritative outside this review.

## Review eligibility

Only sections whose German review has reached `1F`, `2W`, `2A` or `2F` are
eligible. Blank, `1W`, `1A`, missing and unknown German states are blocked.
The gate applies per section, never to an entire chapter. This snapshot contains
343 eligible and 37 blocked sections.
FR/IT review stages start blank; German approvals are not copied as approvals.
`review/manifest.json` lists each section and the reason for its status.

The German workflow snapshot is dated 2026-12-06T14:27:52.092154+00:00. It records a
workflow state, not proof that the current German canonical bytes were reviewed.
It is refreshed explicitly when preparing a later synchronization. It is not a
live connection to German progress.

## Builds and workflow

Use the normal `50ohm-generator`. Automatic builds use its `main` branch;
the initial manifest records the generator commit used for the initial preview.
`review/build-config.json` contains the language-specific configuration; resolve
input and output paths before building from a separate generator checkout.
The review widgets expect `/review_workflow/fr/`, the diff expects
`/50ohm-diff-worktrees/fr/original/` and `/review/`, and edit links target
`review/fr/main`. Pushes to this branch trigger `.github/workflows/review-build.yml`,
which builds its own language catalogs and publishes to
`/home/dev/50ohm_review/fr/`. The workflow checks search assets and deployment
disk space, and updates only this language's clean review worktree with an
explicit fast-forward-only pull. It never advances `original` or initializes
workflow databases. Services and authentication are configured separately on ISQ.

Initialize a separate workflow database using the manifest-aware
`initialize_content_review.py` in `50ohm-review-workflow-tool`. Its normal
reservation API rejects blocked sections; chapter reservations only include
eligible sections. Do not use the unrestricted `load_items.py` for this export.
Administrators and direct GitHub write access can bypass application controls.
Static previews alone do not provide authentication or a working review service.

## Updates and provenance

`review/initial-export.json` is the immutable initial baseline. The identical
initial `review/manifest.json` is the last accepted synchronization baseline.
Both record source commits, per-file SHA-256 values and canonical mappings.
Never regenerate this branch in place or reset it from the canonical.

The update planner compares baseline, reviewer branch and a fresh canonical
export. Reviewer-only changes are preserved. Concurrent changes are reported as
conflicts; a changed German source with unchanged target translation is reported
as requiring translation. Removals and structure changes require examination.
Do not advance the synchronization baseline until the proposed update has been
accepted. No FR/IT canonical importer is part of this test.
