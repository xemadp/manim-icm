# 04 Code — implement the approved beats

## Inputs
- Working — `videos/{name}/storyboard.md`, `videos/{name}/scenes.py`, optional `videos/{name}/voice.wav`
- Reference — `src/identity/theme.py`, `src/identity/style.md`, `src/library/CONTEXT.md`

## Process
1. Confirm both approvals using the status map. Keep the Video entry point. Import only relevant approved scenes. Keep experiments local.
2. Use theme names exclusively for appearance and timing. For new shared roles request approval before changing the theme. Keep physical data and content separate from styling.
3. Run `python -m py_compile videos/{name}/scenes.py` and verify calculations with known cases. Skip previous drafts.

## Outputs
`videos/{name}/scenes.py`

## Check
Agent records compilation, calculation checks, theme usage and coverage of approved beats in `videos/{name}/checks/04/check.md`.
