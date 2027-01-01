# 01 Brief — define one learning outcome

## Inputs
- Working — topic and constraints from the user, existing `videos/{name}/brief.md` if resuming
- Reference — `src/_templates/video/brief.md`, `src/identity/explanation.md`

## Process
1. Run `python src/video.py new {name}` once for a new project. Resume existing folders in place.
2. Fill the brief from the request. Identify audience, outcome, duration, format, concrete example, sources and recording plan. Ask for missing essentials. Disclose third-party licenses before adding anything.
3. Keep the scope small enough for the duration. Skip unrelated videos and the library.

## Outputs
`videos/{name}/brief.md`

## Check
Agent verifies that one observable outcome fits the stated audience, duration and orientation. Write `videos/{name}/checks/01/check.md` per the pipeline.
