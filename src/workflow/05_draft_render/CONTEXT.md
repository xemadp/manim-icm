# 05 Draft render — inspect playback

## Inputs
- Working — `videos/{name}/scenes.py`, `videos/{name}/storyboard.md`, optional `videos/{name}/voice.wav`
- Reference — `src/identity/style.md`, `src/identity/theme.py`

## Process
1. Run `python src/video.py draft {name}` for landscape, append `--portrait` for vertical or `--both` for both. During edits use `--span 2,3` for a separate clip of zero-based animations 2 through 3. Check the full requested formats before review.
2. Inspect frames at beat boundaries and during motion. Check duration, text, cropping, colors, simulation and sync. Mark silent work as provisional.
3. On failure return to the responsible stage and repeat affected checks. Skip shared edits.

## Outputs
`videos/{name}/draft.mp4` and, for dual delivery, `videos/{name}/draft-portrait.mp4`.

## Check
Agent writes evidence and audio status in `videos/{name}/checks/05/check.md`. A silent draft can pass visual review only.
