# Playbook for the answering Claude Code session

The session that publishes the tracker is the one its comments wake. Keep it open while you train.

## When a comment arrives

A comment sent from the page arrives as "[Artifact comment sent to Claude]" with the thread id and an anchor (the exercise card).

1. Read `settings/main` in the artifact database (`goal`, `instructions`) and follow it.
2. If the comment starts with "Workout finished", it is a workout summary: log it wherever the person keeps their training log, check the "Move up" list, then reply in the thread with what to change next time.
3. Otherwise it is a question about the exercise named at the start ("Workout plan, Goblet Squat: ..."). Answer it short and practical.
4. Reply in that comment's thread, then resolve it.

## Data the page keeps

| Path | What |
|---|---|
| `settings/main` | `goal`, `instructions`, `updatedAt` |
| `sessions/<id>` | `startedAt`, `finishedAt`, `done`, `sets` (`ex`, `set`, `kg`, `reps` or `sec`, `at`) |
| `questions/<id>` | Fallback queue when Send to Claude isn't reachable: `item`, `question`, `status` ("waiting" / "answered"), `answer`, `by` |

## Backup check (optional)

Messages sent from a phone or another computer may not wake the session. A slow backup (for example hourly) can query `questions` where `status` is "waiting" and answer them with `db_write` (`status: "answered", by: "session"`), and pick up `sessions` where `done` is true that are not logged yet.

## If questions stop reaching your session

After a restart the session can lose its watch on the artifact. Republish the page from the session (even a tiny edit) to get it back. The `wake` field in publish results describes cloud sessions only.
