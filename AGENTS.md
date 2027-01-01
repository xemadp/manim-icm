# Manim ICM agent map

This repo makes narrated technical videos with Manim Community.

| Task | Read first |
|---|---|
| New project | `python src/video.py new SLUG` then the printed contract |
| Resume | `python src/video.py status SLUG` then the printed contract |
| Quick visual edit | Read the relevant scene and cue. Run `python src/video.py draft SLUG --span START,END` |
| Workflow or uncertain status | [Pipeline and checks](src/CONTEXT.md) |
| Install or troubleshoot | [Human guide](README.md) |
| Change the shared system | [Contribution rules](CONTRIBUTING.md) |
| Adjust appearance | [Theme](src/identity/theme.py), [visual rules](src/identity/style.md), [preview](src/identity/preview.py) |
| Adjust teaching or narration | [Explanation guide](src/identity/explanation.md) |
| Reuse or promote a scene | [Library contract](src/library/CONTEXT.md) |
| Validate structure | [Walk test](CONTRIBUTING.md#walk-test) |

Preserve manual edits. Work locally in videos/ for production. Stop for explicit script and storyboard approvals. Shared changes require approval and a branch PR.

Use the existing .venv interpreter. For a small edit load only affected files and render one orientation unless asked for more. Let Python handle setup, status and renders. Avoid long logs, repeated installs, full repo scans and unsolicited rebuilds. Report the output path and blockers briefly. Leave watch mode to the editor unless requested.
