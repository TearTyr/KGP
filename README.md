# KGP: Kravo Graphics Platform

Screens, motion graphics and drawing for [Kravo](https://github.com/TearTyr/Kravo), written in Kravo and nothing else.
One program becomes an Android app or a Windows EXE, with no HTML, CSS or JavaScript, no Kotlin and no game engine. Its model is GPUI, which draws the editor Zed.

**Status, 1 January 2027: begun.** The first step (K1) draws every kind of shape into a PNG. Nothing of it is on a phone yet. The whole plan is in [docs/PLAN.md](docs/PLAN.md).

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
| Every kind of shape, drawn by the processor into a PNG (K1) | **Built** |
| Reader for Clip Studio brushes (part of K12b) | **Built**, not yet tried on a real brush |
| The rest of part one: letters, then a first native picture on the phone and as an EXE, with one second of motion (K2 to K7) | Next |
| Part two: motion, controls, text input (K8 to K11) | Planned |
| Part three: DrawnDay on KGP, with the studio (K12 to K15) | Planned |
| Comics, animation, motion editor, Linux, web (K16) | Later |

Each step K0 to K16 says in the plan what it needs and how we know that it is finished.

## Try it

With the `kravo` that [ci.yml](.github/workflows/ci.yml) names:

```bash
kravo test --allow-fs ui.kv                  # layout
kravo test --allow-fs tests/pictures.kv      # the picture tests/shapes.png
kravo test --allow-fs studio/sut.kv          # brush files
```
