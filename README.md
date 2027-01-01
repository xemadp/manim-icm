# Manim ICM

A shared workshop for making technical videos with Manim Community and a coding agent.
Clone it once, make videos privately, then improve the shared style through reviewed changes.
The first thing to try is the [identity preview](#preview-the-identity).

| I want to… | Start here |
|---|---|
| Set up a machine | [Install](#install) |
| Turn a topic into a narrated MP4 | [Make a video with Codex](#make-a-video-with-codex) |
| Change colors, fonts or timing | [Edit the identity](#edit-the-identity) |
| Share a reusable scene | [Library contract](src/library/CONTEXT.md) |
| Resume a half-finished video | [Pipeline and status](src/CONTEXT.md) |
| Review a change with my partner | [Contributing](CONTRIBUTING.md) |

## What travels with a clone

Git carries the shared system under [src](src), the agent map, documentation, license,
dependency list and ignore rules. Your local `videos/` folder holds scripts, feedback, Python,
recordings and exports. Manim writes intermediates to `media/`. Neither directory appears
in a fresh clone. Both are created as needed.

**Back up videos separately.** Git cannot recover ignored files. To collaborate on one episode,
transfer its complete folder privately, including approvals and recordings, and agree who edits
which revision. Record the shared commit with `git rev-parse HEAD` for repeatable renders.
A new theme can change the next render of an old project.

## Install

Use Git, a 64-bit Python installation with pip and venv, and a terminal at the repo root.
Use the same Python minor version on both machines when possible. The pinned Manim version
is in [requirements.txt](requirements.txt). The preview uses LaTeX and dvisvgm for equations.
Install FFmpeg for audio conversion and ffprobe for export checks.

```sh
git clone https://github.com/xemadp/manim-icm.git
cd manim-icm
```

If reviewing a PR before it merges, switch to its feature branch first.

### Arch Linux

Install the native build and rendering dependencies. These commands use the system package
manager for native tools and a project environment for Python packages.

```sh
sudo pacman -S --needed git python python-pip base-devel pkgconf cairo pango ffmpeg texlive-latexextra texlive-fontsrecommended texlive-binextra dvisvgm
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

For another Linux distribution install the equivalents, including Python headers and the
Cairo and Pango development headers. If you already have the tools, skip reinstalling them.

### Windows PowerShell

Install Git, Python with the py launcher, FFmpeg and a TeX distribution such as MiKTeX.
Make their commands available on PATH. Let MiKTeX install missing LaTeX packages on first use.
Reopen PowerShell in the cloned folder.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If activation is blocked, use `.\.venv\Scripts\python.exe` in place of `python` throughout.
On Linux the equivalent is `.venv/bin/python`. Re-activate the environment in each new shell.

### Fonts and environment checks

Get [IBM Plex](https://github.com/IBM/plex/releases) from IBM under the SIL Open Font License 1.1.
Install IBM Plex Sans Regular and SemiBold plus IBM Plex Mono Regular, or put their static
TTF files directly in `.venv/fonts/`. Restart the agent after installing system fonts.
Local fonts disappear if you rebuild the environment. No font files ship in this repo.

```sh
python -m manim --version
python -m pip check
latex --version
dvisvgm --version
ffprobe -version
python -c "from src.identity import theme as t; print(set([t.FONT_TEXT,t.FONT_CODE]) - set(t.manimpango.list_fonts()))"
```

The last command should print `set()`. If it names a font, fix the installation before judging spacing.

## Preview the identity

Run from the root with the environment active. The first render may take longer while TeX builds equations.

```sh
python -m manim -ql --disable_caching -o preview-wide src/identity/preview.py Preview
python -m manim -ql -r 540,960 --disable_caching -o preview-tall src/identity/preview.py Preview
```

Open the MP4 paths printed by Manim, or add `-p` to play automatically. Check the palette strip,
heading, body, code, formula and motion. The underline should move across the swatches and the
equation should rearrange. The first swatch matches the page background.

## Make a video with Codex

Open the **repository root** in Codex, or run `codex` there if you use the CLI.
For another coding agent, explicitly ask it to read [AGENTS.md](AGENTS.md) first.
All production instructions are in this clone. You don't need the ICM Architect skill installed.

### 1. Give the agent a usable brief

Copy this prompt and change the topic, audience, runtime and output formats.

> Read AGENTS.md. Start a local video called binary-search for beginners who understand arrays.
> In 60 seconds explain why a sorted list lets us discard half the remaining values.
> Use recorded English narration. Plan landscape and portrait. Show a search for 7 in
> [1, 3, 5, 7, 9]. Keep shared files unchanged. Stop after the script for my approval,
> then stop again after the storyboard. Use the project virtual environment.

The agent copies [the starter](src/_templates/video) into `videos/binary-search/`.
To do this by hand instead, run the following once. An existing folder is protected.

```sh
python -c "import shutil; shutil.copytree('src/_templates/video', 'videos/binary-search')"
```

Fill in brief.md. Use a new lowercase hyphenated slug for each video. Replace binary-search
in the following examples with your own slug.

### 2. Approve the words, then the pictures

Read script.md aloud. Check definitions and examples. Edit the file yourself or ask for a
specific revision. When satisfied, tell the agent “I approve script revision 1. Record my
approval and prepare the storyboard.” Substitute the revision you actually reviewed.

Open storyboard.md. Compare spoken cues with visible words, movement, pauses and time budget.
Check how the layout changes on a phone. An example decision is “I approve storyboard
revision 2 for both formats. Record that and implement it.” Changing approved material
reopens its check. The agent should read your edits before continuing.

### 3. Record and sync

Record the approved English script in a quiet room. Export a WAV as
`videos/binary-search/voice.wav`. Keep your original take. To convert an existing recording
without overwriting a file, use e.g. `ffmpeg -n -i take.m4a -ar 48000 videos/binary-search/voice.wav`.

The starter attaches this WAV at scene time zero. Ask the agent to compare the recording
with each beat and adjust the storyboard if needed. Leave a short hold after the last word.
A silent draft is useful for layout. It still needs narration before delivery.

### 4. Render and review

> Render the approved Video scene both ways. Copy the MP4s into the local video folder,
> inspect the frames, compare the spoken cues with the board and show me the results.

To render manually, run these after implementation. The starter alone displays a placeholder.

```sh
python -m manim -ql --disable_caching -o draft videos/binary-search/scenes.py Video
python -m manim -ql -r 540,960 --disable_caching -o draft-portrait videos/binary-search/scenes.py Video
```

Copy the reported MP4s into your video directory immediately. Manim can reuse the same media
path for other scenes.py files. Inspect both formats at normal speed and on mute. Give timestamps,
what you liked and what you disliked. For example, “At 00:18 hold the selected range longer.
Keep the amber index marker. Try a shorter label in portrait.” Save decisions in feedback.md.

### 5. Finish and deliver

After accepting the draft, request final renders or use these commands.

```sh
python -m manim -qh --disable_caching -o final videos/binary-search/scenes.py Video
python -m manim -qh -r 1080,1920 --disable_caching -o final-portrait videos/binary-search/scenes.py Video
```

Copy both files to the video folder. Check the streams in each with the following command,
changing the filename for portrait.

```sh
ffprobe -v error -show_entries stream=codec_type,width,height,duration videos/binary-search/final.mp4
```

Confirm dimensions, an audio stream and the intended duration. Play the actual export from
start to finish. Listen for clipping or cut-off speech, check equations and small text, and
record acceptance in feedback.md. Back up the entire video folder.

### Resume tomorrow

> Read AGENTS.md and resume videos/binary-search. Report the first incomplete check,
> preserve my edits and continue only as far as the next approval gate.

The [six stage contracts](src/CONTEXT.md) describe what each step reads, writes and verifies.
The files are the project memory. An empty template or an old render cannot establish approval.

## Edit the identity

Start on a feature branch using [the contribution guide](CONTRIBUTING.md).
Open [src/identity/theme.py](src/identity/theme.py) in a text editor. This is the single
control file for the look. Find the name on the left and change its assigned value.
Leave the name intact so every consumer picks up the change.

| Change | Edit | Verify |
|---|---|---|
| Main emphasis | ACCENT_PRIMARY | Underline, code keyword and a real diagram |
| Related concepts | ACCENT_SECONDARY, ACCENT_CONTRAST | Objects stay distinguishable with labels |
| Canvas and type | BACKGROUND, CODE_BACKGROUND, TEXT, MUTED | Body and code remain legible on a phone |
| Typeface | FONT_TEXT, FONT_CODE, HEADING_WEIGHT, MATH_TEMPLATE | Install matching faces on both machines |
| Type scale | TITLE, BODY, LABEL, CODE, EQUATION | Check longest lines in portrait |
| Spacing and geometry | MARGIN, GAP, PAD, STROKE and related dimensions | Check clipping and alignment |
| Motion | REVEAL, MOVE, REPLACE, SHIFT, HOLD | Watch a full transition |
| Beat lengths | INTRO, DETAIL, SUMMARY, DEMO | Check the recording again after any change |

For example, to try a different primary accent, edit only the quoted hex value on the
ACCENT_PRIMARY line. Save, rerun both preview commands, then render a local scene that
uses that accent. Old MP4s do not update automatically. Keep colors out of scene files.
In Python use `from src.identity import theme as t` and `t.text("Index", t.LABEL, t.ACCENT_PRIMARY)`.

For a new visual role, add a named constant and comment, include any new color in PALETTE,
and demonstrate the role in the preview. Document qualitative use in [style.md](src/identity/style.md).
Change teaching conventions in [explanation.md](src/identity/explanation.md).
A new narration cue belongs in the local storyboard. Discuss shared timing changes before
editing the theme. Recheck older scenes that use affected names.

## Improve the system together

Keep experiments under the current video. Ask the agent to propose a change with its source,
then decide explicitly whether to promote it. An approved scene lives in one file under
[src/library](src/library). A shared style improvement belongs in the identity files.
Use a branch and pull request. Never push directly to the default branch. After a merge,
with a clean working tree, use `git switch master` and `git pull --ff-only` to update.
See [CONTRIBUTING.md](CONTRIBUTING.md) for the review checklist.

## Troubleshooting

- **Cannot import src** — open the root and use `python -m manim` from there.
- **Manim missing** — check `python -c "import sys; print(sys.executable)"` points inside .venv.
- **Pango or Cairo build error** — install native headers and pkg-config before retrying pip.
- **TeX error** — inspect the log in media/Tex and install the named missing package,
  often standalone or a math package. Test the preview again.
- **Stale output** — rerun with caching disabled, check the exact output path and reopen the player.
- **Unexpected Git changes** — inspect `git status --short` and `git check-ignore -v videos/binary-search/voice.wav`
  before staging. Keep other people's edits intact.

## License

The shared workspace uses the [MIT license](LICENSE). Manim Community is MIT-licensed.
The ICM Architect link checker retains its MIT notice in [links.py](src/_tools/links.py).
IBM Plex is separately licensed under SIL OFL 1.1. Check licenses before adding assets or code.
