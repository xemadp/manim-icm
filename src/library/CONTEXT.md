# Approved reusable scenes

## Inputs
- Working — `videos/{name}/feedback.md` and the specific approved experiment under `videos/{name}/experiments/`
- Reference — `src/identity/theme.py`, `src/identity/style.md`, `CONTRIBUTING.md`

## Process
1. For reuse, list the Python files here and read only the matching scene. An empty shelf is valid.
2. For admission, obtain explicit approval of the proposal. Remove private media, narration and topic-specific assumptions. Parameterize content and import the shared theme.
3. Put a short purpose, source video slug and approved rationale in the module docstring. Keep one renderable scene per file. Follow the shared PR process.

## Outputs
One self-contained Python file in this directory per accepted scene.

## Check
A collaborator reviews both orientation renders and verifies the module works without the source video's folder before merging.
