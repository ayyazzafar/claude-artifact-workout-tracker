# Claude Artifact Workout Tracker

A dumbbell workout plan and live workout tracker that runs as a [Claude](https://claude.ai) artifact. It walks you through each set, times your rests, logs every set, and sends questions and finished workouts to your Claude Code session, which replies on the page within seconds.

> Unofficial community project, not affiliated with Anthropic. It runs only as a claude.ai artifact, so changes to the artifact runtime can break it.

### Phone

| Plan | Set | Rest | Done |
|---|---|---|---|
| ![Plan](docs/screenshots/1-plan.jpg) | ![Set](docs/screenshots/2-set.jpg) | ![Rest](docs/screenshots/3-rest.jpg) | ![Done](docs/screenshots/4-done.jpg) |

### Desktop

| Plan | Set |
|---|---|
| ![Plan on desktop](docs/screenshots/desktop-1-plan.jpg) | ![Set on desktop](docs/screenshots/desktop-2-set.jpg) |
| **Rest** | **Done** |
| ![Rest on desktop](docs/screenshots/desktop-3-rest.jpg) | ![Done on desktop](docs/screenshots/desktop-4-done.jpg) |

Screenshots use the sample plan in `plan.example.json`.

## What it does

- **Glanceable plan.** Warm-up, supersets and a finisher as short tap-to-open rows, with your last weight beside each exercise.
- **One set per screen.** A big "Use 10 kg" line, dumbbell chips and a reps stepper, sized for sweaty thumbs.
- **Weights that adjust.** Too easy (2+ reps over the top of the range) moves you up one dumbbell for the next set; too hard moves you down; your own pick always wins. Hit the top reps on every set and it moves you up next workout.
- **Automatic rest timer** with a beep, +15 s and skip.
- **No fixed weekdays.** The schedule repeats every N days from the day you actually trained, and shifts when you train on a different day.
- **Ask Claude from any exercise.** "Send to my Claude" posts a comment on that card and wakes the Claude Code session that published the page. "Quick answer" gives an instant reply that only knows the page.
- **Goal & instructions panel.** Every answer follows them, and they are saved with the page.
- **Saved progress.** Every set saves as you go. Pause and resume, start over, finish early or don't save a test run. On Save, a one-line workout summary goes to your session so it can log it.

## What you need

- A claude.ai account that can publish artifacts with the `db`, `comments` and `sample` capabilities.
- A Claude Code session that publishes the page. Comments sent to Claude wake the session that published the artifact.
- Python 3 to run the build script.

## Setup

1. Copy the example plan and make it yours (exercises, dumbbells you own, rests, rules, goal):
   ```bash
   cp plan.example.json plan.json
   ```
2. Build the page:
   ```bash
   python3 build.py --plan plan.json --out out/index.html
   ```
3. Ask your Claude Code session to publish `out/index.html` as an artifact, then declare the capabilities `{"db": {"rules": [{"path": "", "read": "view", "write": "owner"}]}, "comments": {}, "sample": {}}`.
4. Open the artifact, check the Goal & instructions panel, and tap Start workout.

Your session answers questions following [PLAYBOOK.md](PLAYBOOK.md).

## The plan file

`plan.json` holds everything personal and is git-ignored. Fields (see `plan.example.json`):

| Field | What it is |
|---|---|
| `title`, `subtitle`, `pageTitle` | Header text and browser tab title |
| `dumbbells` | The dumbbell weights you own, in kg |
| `everyNDays`, `rounds` | Schedule (2 = every other day) and rounds per superset |
| `rules` | Safety reminders shown as pills under the header |
| `warmup` | Items with `sec` (timed) or `reps` |
| `supersets` | Groups with `rest` (seconds) and `exercises` |
| exercise fields | `id`, `name`, `dose`, `lo`/`hi` rep range, starting `kg`, `dumbbells` (1 or 2), `perSide`, `tag`, `pts` (form tips) |
| `finisher` | Optional timed finisher (`sec`, `sets`, `rest`) |
| `goal`, `instructions` | Starting text for the Goal & instructions panel |
| `restNote`, `doneNote`, `footNote` | Notes on the rest screen, finish screen and page footer |
| `storageKey` | Key for the in-progress workout in this browser |

Keep exercise `id`s stable once you have history: saved sets point at them.

## Keeping every tracker up to date

This repo is the single source of the tracker code. Each tracker's data (sets, questions, goal) lives in its own artifact database, so updating the code never touches it.

- Every built page carries its version (`<meta name="cawt-version">`), taken from `VERSION`.
- Make code changes here, never inside one page: bump `VERSION`, add a line to `CHANGELOG.md`, rebuild and republish to the same artifact URL.
- Don't republish while a workout is in progress: a new version can reload the page mid-set (your progress is kept, but it breaks your flow).

## Files

| File | What it is |
|---|---|
| `template.html` | The page: plan view, tracker, Ask, settings. The plan is injected at build time |
| `build.py` | Builds a page from the template and a plan file |
| `plan.example.json` | A sample full-body dumbbell plan |
| `PLAYBOOK.md` | How the Claude Code session answers questions and logs workouts |
| `VERSION`, `CHANGELOG.md` | Version and history |

## Licence

MIT
