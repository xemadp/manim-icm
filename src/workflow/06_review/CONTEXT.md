# 06 Review — decide what to ship and learn

## Inputs
- Working — `videos/{name}/draft.mp4`, `videos/{name}/feedback.md`, `videos/{name}/brief.md`, `videos/{name}/scenes.py`
- Reference — `CONTRIBUTING.md`

## Process
1. Show all requested orientations. Ask what the creators liked and disliked and at which timestamps. Record answers and local fixes. Repeat affected stages before acceptance.
2. Separate shared proposals from local fixes. State the source slug, benefit and tradeoffs. Apply only explicitly approved proposals via a branch PR.
3. After draft acceptance and recording sync, render `python -m manim -qh --disable_caching -o final videos/{name}/scenes.py Video` (add `-r 1080,1920` for portrait). Copy each result to the video folder. Inspect the exported files with audio.

## Outputs
`videos/{name}/feedback.md`, `videos/{name}/final.mp4` and optionally `videos/{name}/final-portrait.mp4`.

## Check
A person confirms final playback, narration, accuracy and readability for each orientation. Record verdict and filenames in feedback. Keep pending if any required audio or approval is missing.
