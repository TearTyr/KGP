# KGP: Kravo Graphics Platform

Screens, motion graphics and drawing for [Kravo](https://github.com/TearTyr/Kravo), written in Kravo and nothing else.
One program becomes an Android app or a Windows EXE, with no web page, no Kotlin and no game engine.

**Status, 1 January 2027: planned, not built.** The whole plan is in [docs/PLAN.md](docs/PLAN.md).

## What it is for

- **Motion that belongs to the app.** An app opens with a short piece of motion graphics, and its last shapes *become* the start menu. Tubes, morphing shapes, a 3D camera, moving letters, springs.
- **Small, fast, kind to the battery.** When nothing changes, nothing runs.
- **The same on a phone and on a PC.** Android and Windows first, then Linux and the web.
- **Only Kravo.** Also the programs for the graphics chip are written in Kravo.

The first app on it is [DrawnDay](https://github.com/TearTyr/DrawnDay). Its drawing tool becomes a studio with the
mechanics of Clip Studio Paint, compressed into a phone and made for a finger, and it reads your own Clip Studio brushes.

## Where we stand

| Goal | State |
|---|---|
| Kravo makes signed Android apps by itself | **Works** |
| A Kravo app runs on a real phone | **Works**, since today: DrawnDay, still with web pages, on a Redmi Note 13 Pro 5G |
| Design, research and roadmap of KGP | **Done** |
| Part one: a first native picture, on the phone and as an EXE, with one second of motion (K1 to K7) | Next |
| Part two: motion, controls, text input (K8 to K11) | Planned |
| Part three: DrawnDay on KGP, with the studio (K12 to K15) | Planned |
| Comics, animation, motion editor, Linux, web (K16) | Later |

Each step K0 to K16 says in the plan what it needs and how we know that it is finished.
