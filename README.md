# KGP: Kravo Graphics Platform

Screens, motion graphics and drawing for [Kravo](https://github.com/TearTyr/Kravo), written in Kravo and nothing else.
One program becomes an Android app or a Windows EXE, with no HTML, CSS or JavaScript, no Kotlin and no game engine. Its model is GPUI, which draws the editor Zed.

**Status, 2 January 2027: it draws.** [examples/first](examples/first/main.kv) is an Android app with no web page in it: shapes, letters, movement and touch, all from Kravo. [examples/pages](examples/pages/main.kv) is an app of pages: a list that a finger moves, and pages that come and go. DrawnDay's own pages and its opening run on it too. None of it has been tried on a real phone by its makers yet. The whole plan is in [docs/PLAN.md](docs/PLAN.md).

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
| Shapes, letters, movement and touch on Android, without a web page (K1 to K4) | **Built**, tested on an emulated phone |
| Pages that come and go, lists, presses and sliders without a web page (`stage.kv`) | **Built**; on 237,000 steps of a random finger it does the same as DrawnDay's page |
| Reader for Clip Studio brushes (part of K12b) | **Built**, reads the owner's 15 brushes |
| The rest of part one: numbers from a real phone, and the same as an EXE (K5 to K7) | Next |
| Part two: motion, controls, text input (K8 to K11) | Planned |
| Part three: DrawnDay on KGP, with the studio (K12 to K15) | Planned |
| Comics, animation, motion editor, Linux, web (K16) | Later |

Each step K0 to K16 says in the plan what it needs and how we know that it is finished.

## Try it

With the `kravo` and the `apk` (from `android/apk.kv`) of the version that [ci.yml](.github/workflows/ci.yml) names:

```bash
apk key kgp.key                                                # once; never commit it
apk build examples/first --key kgp.key --kravo ./kravo -o KGP.apk
apk build examples/pages --key kgp.key --kravo ./kravo -o pages.apk
apk build examples/scene --key kgp.key --kravo ./kravo -o scene.apk
for f in ui surface pictures gpu font letters motion scene stage effects wire tests/layout tests/letters tests/pictures studio/sut; do kravo test --allow-fs $f.kv; done
```

| File | What it does |
|---|---|
| `ui.kv` | The tree, the layout, and a frame as data |
| `motion.kv` | Curves of time, springs, forms that become others |
| `scene.kv` | Scenes as in After Effects: layers that hang on one another, nulls, cameras, keys |
| `stage.kv` | What moves between two frames, and what a finger does: pages, blades, lists, presses, sliders |
| `effects.kv` | Glow, blur, color split, water and your own, over the whole picture |
| `font.kv`, `letters.kv` | Reads fonts, draws letters |
| `fonts.kv`, `metrics.kv` | Instrument Sans in four weights, and how wide its letters are. Its license is in `fonts-LICENSE.txt` |
| `paint.kv`, `png.kv` | Draws a frame without a graphics card, into a file |
| `pictures.kv` | Which drawings and photos the graphics card keeps |
| `gpu.kv`, `surface.kv`, `wire.kv` | Draws a frame on the phone's graphics card, and hears the finger |
| `studio/sut.kv` | Reads Clip Studio's brush files |
