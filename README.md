# FR learning-material review

This branch provides FR generator inputs for the Swiss learning-material
review. Edit `contents/sections/<section-ident>.md` through the review site.
Question catalogs are supporting inputs from `Revision_3.0.10`, not targets
of this content review.

## Review eligibility

Eligibility is per section: German stages `1F`, `2W`, `2A` and `2F` are allowed.
Blank, `1W`, `1A`, missing and unknown stages are blocked. The proposed current
snapshot contains 342 eligible and 38 blocked sections. German eligibility is
not approval of the translation and is not an automatic live database refresh.

## Builds

`.github/workflows/review-build.yml` builds and deploys this branch on push.
`review/build-config.json` selects the language, review widgets, diff routes and
question catalogs. Language selection retains access to the German source.
Opening or updating a PR against this branch does not trigger this deployment.

## Update and import

`review/initial-export.json` is immutable. `review/manifest.json` records the
latest accepted canonical export and its file hashes. `review/updates/` records
accepted update proposals and the pure export baseline commit for `original`.
Reviewer changes must be compared against that baseline before any update.
Never reset workflow databases, overwrite concurrent reviewer commits or
force-push this branch. Existing reservations and audit history are preserved.

For this initial refresh, reviewers do not yet have access and no editorial
work has occurred; no coordination with reviewers is required. At rollout,
update the comparison `original` worktree and eligibility without deleting
audit history. For future refreshes after access is granted, preserve reviewer
work and recheck the remote tip before merging. Human-review imports into
canonical remain separate; branch publication does not import approvals.
