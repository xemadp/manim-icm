# 05 Draft render — inspect playback

## Inputs
- Working — `videos/{name}/scenes.py`, `videos/{name}/storyboard.md`, optional `videos/{name}/voice.wav`
- Reference — `src/identity/style.md`, `src/identity/theme.py`

## Process
1. Render from root with `python -m manim -ql --disable_caching -o draft videos/{name}/scenes.py Video`. For portrait add `-r 540,960`. Use a distinct output name for a second orientation.
2. Copy the MP4 reported by Manim to the video folder before rendering another video. Inspect frames at beat boundaries and during motion. Check duration, text, cropping, colors, simulation and sync. Mark silent work as provisional.
3. On failure return to the responsible stage and repeat affected checks. Skip shared edits.

## Outputs
`videos/{name}/draft.mp4` and, for dual delivery, `videos/{name}/draft-portrait.mp4`.

## Check
Agent writes evidence and audio status in `videos/{name}/checks/05/check.md`. A silent draft can pass visual review only.
