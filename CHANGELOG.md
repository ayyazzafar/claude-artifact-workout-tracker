# Changelog

Newest first. Bump `VERSION` with every change, add a line here, then rebuild and republish your trackers.

## 1.0.1 (10 Dec 2026)
- Fix: a just-saved workout showed twice under Recent workouts (local copy plus the database copy). History is now de-duplicated by session id.
- Example plan: "one dumbbell in each hand" cue for curls and skull crushers.

## 1.0.0 (9 Dec 2026)
- First public version: plan view, one-set-per-screen tracker, auto weight adjust, rest timer, flexible every-N-days schedule, Ask (Send to Claude + quick answer), Goal & instructions panel, saved sessions, start over / finish early / don't save, workout summary to the session.
- Plan moved into a config file (`plan.json`), built with `build.py`.
