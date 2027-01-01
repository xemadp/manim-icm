# Maintaining the shared workspace

Manual edits by either creator are authoritative. Read the current file and diff before editing.
Preserve existing work, including uncommitted changes. Never reset, revert, overwrite or silently
restyle it. Ask about conflicting intent. For a new shared change, agree on the proposal first.

## How to change our look

1. Start a branch from an up-to-date default branch with a clean working tree. Run
   `git switch -c identity/adjust-accent`.
2. Edit the relevant assignment in [theme.py](src/identity/theme.py). Keep each value in
   one place. For a new role update the preview too. Qualitative choices belong in
   [style.md](src/identity/style.md) or [explanation.md](src/identity/explanation.md).
3. Render both [preview formats](README.md#preview-the-identity) and a representative local shot.
   Inspect readability, timing and consistency. Record the source slug and rationale in the PR
   and a nearby comment or guide entry for changes learned from a video.
4. Run the walk test. Stage exact files and review the diff. Open a pull request for your partner.

```sh
git add src/identity/theme.py
git diff --cached
git commit -m "Adjust primary accent for diagram readability"
git push -u origin HEAD
```

Run the push only on your feature branch. Open the branch on GitHub and choose **Compare & pull request**.
Describe before/after, approval, render checks and any remaining TODOs. Never push to master or main.
Keep recordings and drafts private, including in PR attachments unless agreed.

## Adding things

- **One video** — follow the [production guide](README.md#make-a-video-with-codex). Try ideas in
  the local experiments folder. Never force-add ignored work.
- **A reusable scene** — follow the [library contract](src/library/CONTEXT.md).
- **A workflow improvement** — edit the relevant stage contract and the matching starter only
  if its output shape changed. Update the map when navigation changes. Try a fresh local copy.
- **An outside asset or dependency** — tell both maintainers the license before adding it.
  Record source, permitted use and required notices. Never assume a video's content is MIT.

After each review ask what worked and what did not. Write the answers in the video's feedback.md.
Propose one specific improvement at a time with its source slug. Leave unapproved ideas local.
Only implement the exact change the creators approve. Keep its origin understandable without
access to the private video folder.

## Walk test

Run `python -I src/_tools/links.py . --skip videos --skip media` from root. The root argument
includes the top-level guides. The checker skips templates and dynamic placeholders, so also
copy the template to a new slug and check actual inputs at each handoff.

Start at [AGENTS.md](AGENTS.md) without chat history. Reach any task in two further reads.
Check each contract names inputs, process, outputs and a stop condition. Verify status from disk,
including an unapproved script, a failed check and a changed board. Keep the map free of content,
each fact in one home and each stage with its inputs under roughly 8,000 tokens. Explain structural
exceptions where they occur. Test both renders after theme changes and inspect the staged file list.
