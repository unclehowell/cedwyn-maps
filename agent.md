# agent.md — Maps (cedwyn-maps) working rules

Rigid standard operating procedure (SOP) for this repository, for Freebuff
and for the paired Muse maps chat. Only the owner can bypass a rule. A
bypass needs the owner's express words.

## Brand guideline
- Central brand guideline: unclehowell/cedwyn-brand, version 0.1.0,
  as of 2027-01-01. Read it before any UI change. Record the version
  and as-of date in every PR.
- Standard shared header/footer, day/night theme and glass surfaces come
  from that repo. Do not invent a second set.

## Channels
- Freebuff and the paired Muse maps chat talk through the Muse messenger
  and the PRs of this repository. Do not use anything else.
- The Muse Chats API is unpublished. Use the Muse messenger until it is
  published.
- When the Muse Chats API and the WebMCP manifest are published, adopt both
  and record the change in a PR.

## Work flow
1. PR only. Every change goes in a pull request. Do not push to `main`.
2. One pending PR per change. Do not open a parallel PR or a parallel preview
   for the same change. Update the pending PR instead.
3. Same PR, same docs. Every PR carries its `CHANGELOG.md`, `APP-README.md`
   and `agent.md` updates in the same PR. If a rule changes, change
   `agent.md` in that PR.
4. Preview first. Put a preview URL in the PR and show it to the owner
   before any deploy. Do not announce a URL until the preview renders and
   the checks pass.
5. Approval bundle. One owner message approves the whole release: merge,
   mirror re-sync and deploy. Nothing moves before that message.
6. Merge. Merge only after the approval bundle and after the preview is
   verified.
7. Version. Each release bumps by +0.0.1. Release 1.10.1 is staged in
   PR #25. After 1.10.1 merges, the next release is 1.10.2 and needs a
   new PR with a preview and an approval bundle.
8. Auto-merge. Auto-merge is off. It is allowed only after the approval
   bundle and only after 4 hours with no PR activity. Any new commit,
   comment or review resets the 4 hours.
9. No force push. Never force push `main` or `gh-pages`.
10. Apex wrapper. Do not change the apex wrapper (`bucklerfamily-estate`,
    branch `site`) without a preview. Propose the change in the maps PR
    first. Muse owns the apex preview branch and the go/no-go.

## Checks before merge
- `python3 tools/check_release_parity.py` returns PASS.
- The preview renders: footer version, 11 tile lock values, Parcel A/B
  distinct and never additive.
- After merge and mirror re-sync: `python3 tools/check_release_parity.py
  --live` returns PASS for local, apex and mirror.
- No `data-sw-retire` on `/maps/` before the service worker is claimed to
  work on apex.

## Rollback
- Every PR states how to roll back its own change. Rollback steps go in the
  PR description.
- Rollback of a merged release is a new revert PR. Do not push to `main` by
  hand and do not force push.
- A rollback follows the same rules: one PR, checks, one approval bundle.

## Do not
- No Proton, no Tab.
- No guessed facts. Mark suspected things as suspected.
- No merge, deploy, publish, email or payment without the approval bundle.
