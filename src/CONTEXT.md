# One pipeline per video

Run commands from the repository root. Replace {name} with a unique lowercase kebab-case slug.
Use the same slug throughout. Run `python src/video.py status {name}` for a quick route.
Status is advisory. Verify approvals before coding and reset changed decisions to pending.
Keep the template revision line, replacing Approval pending with `Approved by <person>`
only after explicit approval. Increment changed revisions and update the board’s script revision.
The renderer does not grant approvals or replace checks. Read only the current contract and its named inputs.

| Next action | Completion evidence inside videos/{name}/ |
|---|---|
| [Brief](workflow/01_brief/CONTEXT.md) | brief.md and checks/01/check.md |
| [Script](workflow/02_script/CONTEXT.md) | script.md approved by a person |
| [Storyboard](workflow/03_storyboard/CONTEXT.md) | storyboard.md approved by a person |
| [Code](workflow/04_code/CONTEXT.md) | scenes.py and checks/04/check.md |
| [Draft](workflow/05_draft_render/CONTEXT.md) | draft.mp4 and checks/05/check.md |
| [Review](workflow/06_review/CONTEXT.md) | feedback.md with human verdict and final.mp4 if accepted |

This file lives under src/ to keep the shared system together. Per-video files replace stage output folders so local work stays private. Separate check folders prevent verdicts from overwriting one another.

Resume at the first missing, stale or failed check. Templates never count as completed work.
For automated checks create the listed parent folder and write check.md with first line
`pass` or `fail: <why>`, followed by evidence. Stop on failure or missing required inputs.
Keep unknowns as TODO. Ask only for blocking details. Record the person's approval against
the specific revision in the artifact. Never approve on their behalf. After changes, recheck
affected stages and obtain fresh approval for changed scripts or boards. Preserve human edits
and prior decisions. When in doubt about a revision, ask. For long videos load one beat
and its dependencies at a time. Keep experiments within the current video's experiments/ folder.
