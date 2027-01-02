# Kravo Graphics Platform (KGP): the plan

*Written 1 January 2027. Based on TearTyr/Kravo at `95caf73` (branch `dev`) and TearTyr/DrawnDay at `2138703`. This is a plan: nothing in it is built unless it says so. "You" is TearTyr, the owner.*

Words used here: **exists** = in the repository today. **Proposed** = to be built. **Measured** = timed for this plan with small test programs on one 2.1 GHz Xeon core, not on a phone. **Reported** = somebody else's claim, with a link.

## Context: why, and what should come out

**A language that stops at the console is half a language.** Whoever writes Kravo should not need a second tool for the screen: no HTML, no Kotlin, no game engine. Windows, buttons, *motion graphics* and drawing belong to Kravo itself, in an Android app and in a Windows EXE alike, from the same source.

**The picture to reach** is a short motion graphics video that the owner chose: when an app opens, a short piece of motion graphics plays. Its last shapes turn into a calm, beautiful start menu in the middle of the screen. This is the reason for KGP. It is not decoration to be added at the end, so motion is a layer of the design from the first package on.

DrawnDay is the first app to show it. Today its logic is Kravo and its screen is a web page in Android's WebView, and its drawing tool is an early alpha. It becomes a real studio: **the mechanics of Clip Studio Paint, compressed into a phone, with your own Clip Studio brushes** (section 9).

Android and Windows come first, then Linux and the web. Apple is not a target.

**Only Kravo.** Every line of KGP that we write is Kravo: no C, C++, Rust, Java, Kotlin, JavaScript or shader language, and no library from outside.

| Where others use another language | KGP |
|---|---|
| Android screen: Kotlin or Java | Kravo, compiled to Android's format by `android/compile.kv`, as today |
| Windows and Linux: C libraries such as SDL | Kravo that calls the system's own functions directly |
| GPU programs (shaders): GLSL | A small part of Kravo, which KGP translates into what the graphics driver accepts |
| Web: JavaScript | Kravo through `kravo translate` |
| Fonts, PNG, PSD, brushes, layout | Kravo |

What stays foreign is what belongs to the device: Android, Windows and the graphics driver. We ask them for a window and a picture, as every program must.

**Goals:** beautiful motion, small, fast, kind to the battery, easy to read aloud, owned by Kravo.

## The plan on one page

1. **A frame is data.** The Kravo program describes a picture as a compact block of bytes. A small *painter* draws it. Painters can be exchanged (OpenGL now, Vulkan later, CPU always), so nothing depends on one graphics API or system.
2. **Two kinds of drawing, no more.** *Shapes* (boxes, round corners, shadows, gradients, letters) for the interface, and *meshes* (any outline, tubes, 3D, shapes that turn into others) for motion graphics. Two small shaders, written in Kravo too.
3. **A motion scene is data too.** It is written in Kravo and played by the painter on its own. So it stays smooth while the app behind it is still loading.
4. **Outside of motion, nothing runs.** No change means no frame, no CPU and no GPU work.
5. **Phones and PCs are equal.** The Android screen part is compiled by Kravo itself, as today. The Windows part is Kravo calling Windows directly.
6. **Every screen can be seen without a phone.** The CPU painter writes a PNG, so agents can look at their work and tests can compare pictures, also at any moment of an animation.
7. **First result (K5, K6):** the same small app on your phone and as an EXE, with shapes, text, a button and one second of real motion, showing its own frame times and memory. Only then is the rest built.

## What we learn from others

| Project | What it does | We take | We leave |
|---|---|---|---|
| [GPUI](https://zed.dev/blog/videogame) (Zed; Discord's new desktop app) | Boxes and shadows are formulas on the GPU; letters are drawn once into an atlas; equal things go together in one draw. Since late 2026: solid parts first, kept layout, animations that do not rebuild their parents | All of that, from the first day | Its habit of building most of the picture again each frame (below); Rust; a desktop-first design |
| [Flutter Impeller](https://docs.flutter.dev/perf/impeller) | All shaders are known at build time, so nothing stutters the first time. Vulkan first, OpenGL fallback; about 100 KB per processor type | A fixed, tiny set of shaders, compiled once at start | A large engine and a second language |
| [Clay](https://github.com/nicbarker/clay) | Layout in one C file; gives a flat list of drawing commands that any renderer can draw | Layout ends in a flat list and knows nothing of the GPU | Rebuilding all layout each frame |
| [Slint](https://slint.dev/blog/porting-slint-to-microcontrollers) | Ran on a microcontroller with 264 KB of RAM by drawing line by line, only what changed | A CPU painter that redraws only damaged areas | A separate UI language |
| [Xilem / Masonry](https://github.com/linebender/xilem) | A light description on top of a retained tree. A contributor named missing [styling](https://poignardazur.github.io/2025/03/24/plan-for-linebender-post-mortem) as the big blocker | Retained tree; themes from the first control on | Describing the whole screen again on each change |
| [Vello](https://lib.rs/crates/vello_hybrid) | CPU prepares paths, GPU only fills; says itself it is not ready for production | The same split for paths | Compute shaders |
| [Slug](https://terathon.com/blog/decade-slug.html) | Letters drawn from their curves on the GPU; patent given to the public in March 2026 | A later option for very large or zooming text | Not needed at the start |
| [Rive](https://rive.app/renderer) | Motion graphics with states, drawn on the GPU by its own open renderer; it stops by itself when nothing moves. On Android its libraries added [about 12 MB for four processor types](https://phabricator.wikimedia.org/T433250) in one test | Scenes as small data, states that react to touch, soft edges without a blur pass | Its size and its separate editor as the only way to make a scene |
| [Krita](https://docs.krita.org/en/reference_manual/brushes.html) | A full painting program with many brush engines, with an Android beta [for tablets, not phones](https://play.google.com/store/apps/details?id=org.krita) | Ideas from its open manual: brush settings, mixing colors, stabilizers | **Its code.** It is [GPL-3.0](https://apt.izzysoft.de/fdroid/index/apk/org.krita?repo=main): copying any would put DrawnDay under that license, and Kravo allows own work only |
| [Red](https://www.red-lang.org/2018/04) | The closest relative: a language with its own tools that showed native Android apps without Java code in 2018 | Proof that it can be done | Its Android support was announced, and we found no sign of a finished release. So: small steps that each end on a real phone |

**GPUI is the reference, with two lessons from its makers and users:**

1. **Battery needs a retained design.** Zed's own [November 2026 report](https://zed.dev/blog/this-month-in-gpui-2026-11) says that GPUI leans toward building everything anew, and links high battery use to its weak support for keeping things. Its fixes are the best evidence we have for what matters: splitting round boxes into a solid middle and thin soft edges, drawing solid parts first, and related changes cut GPU time by 47 to 81% in Zed's own screens; animations that leave the rest alone cut the CPU from 21% to 6% in a test with 200 moving icons. KGP starts where GPUI is now heading: it keeps the tree, the layout and the last frame, and animates outside the program.
2. **Discord did not put GPUI on phones.** As [reported](https://www.infoq.com/news/2026/11/discord-rust-rewrite-gpui-zed/), its new *desktop* app uses GPUI, while Android and iPhone keep the system's own views over shared Rust code. About 290 MB of memory is an early figure from internal builds, not a benchmark. GPUI on Android exists only as [community experiments](https://github.com/itsbalamurali/gpui-mobile), one of which says that keyboard input, accessibility and lifecycle are not finished. So a phone-first framework of this kind has no ready model to copy. That is our chance, and it is why keyboard and accessibility have a package of their own (K10).

*The pages of zed.dev and the news sites could not be opened from the work environment; these facts come from search extracts of them. Check the originals before quoting the numbers elsewhere.*

## 1. Kravo today

**Exists and helps:**

- Compiler, runtime and command are written in Kravo and build themselves for x86-64 and ARM64. No LLVM, linker or C library. "Hello, world" is about 3 KB. Speed is near C with the same checks (`docs/NATIVE.md`).
- `android/apk.kv` makes a signed APK. `android/compile.kv` + `android/dex.kv` compile `android/host/host.kv` to DEX; `android/host/names.txt` lists the Android types it may use. An emulator with Android 17 tests the result on GitHub.
- `apps/lib/ui.kv` (987 lines) is a working prototype of the UI core: retained tree, reactive state, rows and columns, focus, taps, damage areas, and `semantics()` for screen readers. It draws characters, not pixels. Its test compares 120 random changes with a tree built from nothing.
- `use zip`, a PNG writer (in DrawnDay's `icon.kv`), `at the same time` for all cores, `kravo translate` to JavaScript.
- On Windows the runtime already calls system functions directly (`raw.import` in `native/rt/win.kv`), though only for its own needs. This is the seed of the Windows part.
- ARM64 code already leaves register `x18` to Android, and programs are position independent. Both are needed if Kravo code later runs inside Android's process.

**Does not exist.** Do not assume it:

- Any graphics output: no window, GPU, fonts or pixels.
- Calls to the system's own libraries, such as the graphics driver. Programs for Linux and Android talk only to the kernel; on Windows only the runtime calls system functions.
- Shared libraries (`.so`): `native/elf.kv` writes only whole programs.
- Lists with 1 or 4 bytes for each number. Every number takes 8 bytes.
- Binary output to another program: `sys.write` takes text.
- `float` in the DEX compiler, and threads in Kravo programs.
- A native screen on a real phone. What **is** proven since 1 January 2027: DrawnDay, with its web pages, runs on the owner's Redmi Note 13 Pro 5G. Its Kravo program starts and answers there, and the edges, the dark look and the four pages are right (the owner's screenshots).

## 2. DrawnDay today

| Part | Where | What happens to it |
|---|---|---|
| Diary, goal, best of day/week/month/two months/half a year, streaks, stars | `diary.kv` | **Stays as it is.** KGP screens call `diary.answer(...)` directly, without JSON |
| Dates | `days.kv` | Stays |
| "An idea, if you need one" | `ideas.kv` | **Gone, by the owner's wish:** the app never tells you what to draw |
| Finding the sheet of paper in a photo | `paper.kv` | Stays |
| Storage: `diary.json`, its copy, `saved/` | `diary.kv`, host | Stays, same format, so nobody loses a drawing |
| Reminders, alarms after a restart, camera, file choice | `android/host/host.kv` | Stays; gets a path that is not JavaScript |
| Screens, dialogs, settings | `pages/app.js`, `index.html`, `style.css` | New, in KGP |
| Drawing tool: 5 brushes, pressure, 2 layers, undo, zoom, draft | `pages/draw.js` | Replaced by the studio of section 9 |
| Turning the sheet flat, removing shadows | `pages/crop.js` | Moved to Kravo nearly line by line; it is plain arithmetic |
| JPEG and PNG files | the browser, `encode.js` | Android's decoder and encoder through the host at first, then an own one in Kravo (K15); PNG is already in Kravo |
| Timer, "already reminded", "there is a draft" | the page's `localStorage` | Moves into the diary. The last web version must hand these values over first, because a native screen cannot read them |

**What the browser gave for free and KGP must build:** text fields with the phone's keyboard, sliders, time choice, lists that scroll with momentum, dialogs, picture decoding, dark colors, focus, screen reader support, the back gesture.

**No feature disappears silently.** Package K12 begins with a checklist of every feature in the three scripts, and DrawnDay switches over only when each line is ticked.

## 3. Architecture

```text
   an app in Kravo (DrawnDay, later Kravo Pocket, yours)
        |
   KGP UI        controls, layout, themes, text fields, navigation, semantics
   KGP Motion    timelines, springs, morphs, camera, moving letters
   KGP Paint     brushes, layers, tiles, undo (only for apps that draw)
        |
   KGP Core      tree, state, events, focus, what changed
        |
   KGP Render    shapes, meshes, letters, pictures, layers ->  ONE FRAME (bytes)
        |                                                        |
   =====|================ the border: only bytes cross =========|=====
        v                                                        v
   Platform host: window, touch, keys, lifecycle        Painter: CPU | OpenGL ES | Vulkan | WebGL2
```

**KGP Core** grows out of `apps/lib/ui.kv`. Components rebuild only when state they read has changed; layout only where sizes changed.

**KGP Render** turns the tree into a frame. A frame has:

| Part | Holds |
|---|---|
| Shapes | 64 bytes each: box, corner radius, border, softness, two colors, gradient direction, place in the atlas, number of its clip and its slot |
| Meshes | Triangles with a color at each corner, in 2D or 3D, each with an optional second form to turn into |
| Camera | One 4 × 4 table of numbers for each scene, for flights and depth |
| Clips | Boxes with round corners; for scenes, any shape as a mask |
| Draws | "These shapes, this texture, this target, this blend"; neighbors that can go together are one draw |
| Textures | Only the areas that changed |
| Slots | Values that the painter moves by itself: one change, or a whole timeline with many keys |

- **Only whole numbers cross**, in 1/64 of a point. So Kravo needs no 32-bit floats, and all painters get the same input.
- **Letters are drawn once.** Kravo reads the TrueType file, draws each letter once into an 8-bit atlas (1 MB to start with), and reuses it. Small icons use the same way. Large or moving outlines become meshes instead, cut into triangles once by Kravo, because a mask would have to be drawn anew for each size.
- **Shadows** use the known [one-step formula](https://madebyevan.com/shaders/fast-rounded-rectangle-shadows/) for a blurred round box (public domain): no blur passes.
- **Layers** (own textures) only where needed: fading groups, a drawing sheet, a scrolled area that stays the same.
- **Slots** are the trick for smoothness. The program says once "move this from 0 to 300 in 250 ms with this curve" and sleeps. The painter does the steps. A scroll that glides, a button that fades, a sheet that slides in cost no Kravo work per frame, and a pause of the garbage collector cannot make them stutter. Apple's Core Animation is built on this idea, and GPUI moved its animations out of the rebuild for the same reason.
- **The host may forget.** Android can take the GPU context away at any time. Then the host asks for everything, and the program sends it again.

## 4. Android

The smallest reliable host is the one that exists, with a second screen type beside the WebView one.

| Need | How |
|---|---|
| Surface and GPU | `GLSurfaceView` with OpenGL ES 3.0, drawing only when asked. It brings the context, its thread and its loss. No Kotlin, no NDK, no androidx |
| The app's program | As today: its own process, `lib/arm64-v8a/libapp.so`, talking over input and output |
| Touch, pen | Position, pressure, tool, and the points between two frames, one line each |
| Keyboard | An `InputConnection` for the phone's keyboard, with text that is still being composed |
| Screen size, density, edges, dark mode, rotation, back | Events to the program; layout in density-independent units |
| Pause and the end of the process | The program saves at "pause" and can always start again from files |
| Screen readers | An [`AccessibilityNodeProvider`](https://developer.android.com/reference/android/view/accessibility/AccessibilityNodeProvider) fed by `semantics()`, as Chrome does for its own drawing. Android's test tool reads the same tree, so `android/device.kv` can test KGP apps by their words |
| Camera, pictures, reminders, permissions | Exist in the host; called from Kravo instead of from a page |

**Why a separate process first.** All of it exists, a mistake in the program cannot crash the screen, and the cost is small: a round trip over a pipe took 0.03 ms, and 0.18 ms with 256 KB (measured). Its weak spot: since Android 12 the system may [end such child processes](https://github.com/agnostic-apollo/Android-Docs/blob/master/en/docs/apps/processes/phantom-cached-and-empty-processes.md) when there are more than 32 on the phone or one works hard in the background. So the host restarts the program, and it must come back where it was.

**Inside Android's process, later.** Kravo as a `.so` that calls the GPU itself is the better end state, and Linux needs the same kind of calls. It needs new work in the compiler (L10). Package K7 decides with numbers from the phone. Only the transport and painter change then; frames, layout, text and apps do not.

**The first phone: Xiaomi Redmi Note 13 Pro 5G** (the owner's). [Snapdragon 7s Gen 2](https://www.mi.com/global/redmi-note-13-pro-5g/specs/), 120 Hz, 2712 × 1220 points, 8 or 12 GB of memory. What it means for KGP:

- It is a middle-class phone. What is smooth here is smooth on most newer ones, so all budgets in section 10 are for this one.
- It has 3.3 million points, a quarter more than the 1080 × 2400 of my tests. One more reason for the GPU and for drawing each point only once.
- Xiaomi's system [closes apps in the background](https://www.mi.com/global/support/faq/details/KA-484711/) more readily than others. K0 and K5 therefore also test: a reminder after a night, and the program's own process after switching apps. If the process does not survive, L10 moves forward.

### Windows, as an equal

One process, one EXE, nothing to install. The host is a Kravo file that calls `user32`, `gdi32` and `opengl32`, which are part of every Windows.

| Need | How |
|---|---|
| Window, mouse, keys, text input | Windows functions; Windows also has to call *into* Kravo for its messages. That is new work in the compiler (L8) |
| GPU | OpenGL 3.3, with the same shaders but for their first lines. Where a PC has no usable driver, the CPU painter |
| Pen | [`WM_POINTER`](https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-pointer_pen_info): pressure from 0 to 1024 and tilt, without an extra driver. Later Wacom's older Wintab too: [Blender had to support both](https://projects.blender.org/blender/blender/issues/87499) |
| Screen readers | UI Automation, fed by the same `semantics()`; after the first release |

## 5. Rendering backends

| | For | Against | Decision |
|---|---|---|---|
| **OpenGL ES 3.0** | On nearly every phone ([dashboard](https://developer.android.com/about/dashboards): 89 to 98% even have 3.2). Android has ready classes for it, which our Kravo host can use at once. Same feature set as WebGL2 | [Google calls Vulkan the main API](https://developer.android.com/games/develop/vulkan/overview) now; ES is supported but gets nothing new | **First** |
| **Vulkan** | The future on Android; less driver work per frame | Far more code; no ready Android classes, so it needs L10 first. A UI with five draws gains little | Later, behind the same frame |
| **CPU, in Kravo** | Works everywhere, same picture everywhere, needs no driver | Uses more battery for large moving areas | **First too**: for tests, for agents, and as fallback |
| **WebGL2** | The web target with the same shaders | The painter has to go through `kravo translate`; only for the web | Later |
| Android's `Canvas`, Skia, wgpu, SDL | Quick to start | Not ours, large, or ties us to Android | No |

## 6. Where things go

KGP has **a repository of its own**, under the owner's account, and names the exact Kravo version it builds with, as DrawnDay does today. What belongs to the language stays in the Kravo repository: L1 to L11, the DEX compiler, the writers of EXE and APK files. So a change that needs both is two steps: first Kravo, then KGP moves to the new version.

```text
KGP (the new repository)
  frame.kv             the frame: its parts, writing and checking it
  core/                tree.kv state.kv events.kv focus.kv semantics.kv     (from apps/lib/ui.kv)
  ui/                  layout.kv theme.kv text.kv button.kv list.kv field.kv dialog.kv ...
  render/              shapes.kv mesh.kv atlas.kv font.kv path.kv picture.kv slots.kv
  motion/              timeline.kv ease.kv morph.kv tube.kv camera.kv letters.kv
  studio/              brush.kv layers.kv tiles.kv select.kv fill.kv undo.kv psd.kv
  paint/               cpu.kv png.kv shader.kv (the two shaders, in Kravo) translate.kv (from Kravo to the driver's form)
  hosts/               android.kv windows.kv picture.kv (to a PNG), later linux.kv web.kv
  examples/first/      the proof of concept
  tests/               pictures that must come out, tree and layout tests
  hosts/surface.kv     the GPU screen for Android, in Kravo for DEX; Kravo's APK tool learns to take a host part from a package
  docs/PLAN.md         this plan;  AGENTS.md  the rules of section 13
```

**Part of Kravo, not an add-on.** After installing Kravo, `use "kgp"` simply works, and one command makes each kind of app (proposed):

```text
kravo build app.kv --for android      an APK
kravo build app.kv --for windows      an EXE, with a window instead of a console
```

The `kravo` command is 3,308,032 bytes and its limit is 3,335,000, so KGP does not fit *inside* it. It is installed beside it.

Rule for all files in the KGP repository but `hosts/`: no word about Android, windows or OpenGL.

## 7. What the language and compiler need

| | Need | Why | When |
|---|---|---|---|
| L1 | **Packed lists**: 1, 2 or 4 bytes for each number | Frames, atlas, pictures. A full phone screen took 51 MB in a plain list (measured). Lists of `true`/`false` already take 1 byte, so the runtime knows the idea; `PLAN.md` H2 wants it anyway | K13 |
| L2 | Binary output, `sys.write_bytes(list)` | Sending frames | K4 |
| L3 | `float` and more Android types in the DEX compiler | Touch positions are floats | K3 |
| L4 | Names for arguments in calls with a dot: `ui.column(gap: 8)` | Refused today | K11 |
| L5 | A block after a call, and `name "text"` | The declarative form, below | K11 |
| L6 | Each turn of `for each` gets its own variable in functions made there | Today all buttons made in a loop act on the last item | K11, needs your decision |
| L7 | `kravo check` warns when a function changes a top-level name by accident | It happened with three names in one test program for this plan, and gave wrong numbers until it was noticed | K11 |
| L8 | **Calls from Kravo straight to Windows' own functions, and back from Windows into Kravo.** No C code: the compiler writes the machine instructions itself | A window and OpenGL in an EXE | K6 |
| L10 | The same for Linux and Android, and Kravo programs as shared libraries (`.so`) | In-process Android, Linux, Vulkan | after K7 |
| L11 | **Shaders in Kravo:** numbers, `if`, arithmetic and small functions, translated for the GPU | Nothing but Kravo; and the CPU painter and the GPU run the *same* lines, so they cannot drift apart. Brushes use it too | K1 first version, K4 |
| L9 | Short collector pauses (`PLAN.md` M2) | Only if the phone shows pauses; slots hide most | after K5 |

**The declarative form.** All of it is an error in today's parser (tested), so it breaks no program. It is ordinary Kravo, not a second language:

```kravo
use "kgp" as ui

to home():
    ui.column(pad: 24, gap: 12):
        ui.label "DrawnDay"
        for each d in drawings:
            ui.picture(d.name): open_one(d) end
        end
        ui.button "Start drawing": open(studio) end
    end
end
```

- **One general feature:** a block after a call is handed to that function as its last argument. A `column` runs the block at once and collects what is made in it; a `button` keeps it for the press. So `if` and `for each` work inside without any extra rule.
- It differs from the sketch in your brief in two ways: blocks close with `end`, as everywhere in Kravo, and the word is `label`, because `text(x)` already turns a value into text.
- Until K11, the same screens are written with lists and `when(): ... end`, which works today. So the syntax holds nothing up.

## 8. Motion: what your video needs

I went through all 164 frames (5.5 seconds, 30 per second). What makes it feel the way it does is that **nothing ever disappears: each thing becomes the next one.** Two pink blocks grow into tubes, the tubes turn into lines, the lines start to wave, and the waves fly through a 3D collage.

| In the video | What KGP needs for it | New against the first plan? |
|---|---|---|
| Pink tubes that stretch, turn and wave | **Tubes**: a curve with a thickness and a gradient across it | Yes |
| Circle and crescents, square to spiral, barcode to picture | **Morphs**: two outlines with the same number of points, blended on the GPU | Yes |
| Flight through paper panels, the tunnel, the turning card | **Camera and depth** | Yes |
| Line drawings that appear, rings, star of blue lines | Lines drawn from 0 to 100% of their length | Yes |
| Rainbow and two-color surfaces, soft pink balls | Gradients between corners and around a center | Partly |
| Checker and dot patterns | Patterns as a formula in the shader | Yes |
| "BLUE", letters falling along a circle | Each **letter as its own shape** on a curve | Yes |
| A picture cut by a moving shape | **Masks** | Yes |
| Hard cuts on a beat, fast start and soft stop | A **timeline** with easing curves, cuts and overlap | Yes |
| Photo of the laptop | A picture as a texture | No |

**How a scene is written** (proposed; needs L4 and L5):

```kravo
to intro():
    motion.scene(seconds: 2.2):
        left = motion.tube(line_a, width: 40, colors: pink)
        motion.at(0.0): left.grow(from: 0, to: 1, over: 0.3, ease: "snap") end
        motion.at(0.4): left.wave(height: 60, over: 0.5) end
        motion.at(1.6): left.become(start_button, over: 0.6, ease: "spring") end
    end
end
```

The last line is the heart of it: **the intro ends by becoming the menu.** There is no cut between "animation" and "app".

**Opening an app, step by step:**

1. Android shows its own [start picture](https://developer.android.com/develop/ui/views/launch/splash-screen) for a moment; an app cannot remove it. Ours has the same background and the same first shape, so the scene grows out of it.
2. The intro plays, about 2 seconds, while the app loads behind it.
3. Its shapes settle as the start menu in the middle: for DrawnDay **Draw**, **Continue**, **Take a photo**, **Choose a file**. They arrive one after another on springs, and react to the finger at once.
4. A tap skips at any time. A full intro once a day, a half-second version at other starts. With the system's "remove animations" setting there is only a soft fade.

**Springs everywhere.** Buttons, sheets and pages use the same engine with springs in place of fixed times, so a movement can be caught and turned around in the middle.

**An honest limit.** KGP can *play* such a scene. The scene itself is artwork: a video like this is made by a skilled person over days. So we need ways to make them: in Kravo code first, then outlines from SVG files, then 3D shapes from the open file formats that Blender can save, read by Kravo, and at last a **motion editor made with KGP** (K16). Your video serves as the direction for style; our scenes are our own, because it is somebody's work.

**Cost.** A scene like this draws more than any menu. Budget: 20,000 triangles, 16 MB of GPU memory, full frame rate, all of it freed when the scene is over. Two seconds cost the battery next to nothing; what never happens is a scene that loops behind a menu.

## 9. The studio: Clip Studio Paint, compressed into a phone

**The goal in one sentence:** everything you do in Clip Studio Paint 5 on a PC, on a phone, with a finger. ibis Paint is no model for this any more.

**Compressed does not mean less.** Nothing is left out because the screen is small. It takes *fewer steps and less room*. Clip Studio's own phone version [has the functions of the PC](https://support.clip-studio.com/en-us/faq/articles/20230045); the trouble is a PC's worth of panels on six inches. So we keep the mechanics and design the handling anew.

| On the PC | On our phone |
|---|---|
| Tool, sub tool, tool property and sub tool detail: four panels | **One brush button.** Tap: your last brushes. Hold: all brushes in groups. Pull up: size, opacity, stabilizer. Pull further: *every* setting, in Clip Studio's groups |
| Size and opacity panels | One thin slider at the edge, under the thumb |
| Color wheel, sets, history | One color button; hold and slide on the wheel without opening anything |
| Layer panel | A strip at the side; swipe a layer to clip, lock or hide it |
| Keyboard shortcuts | Gestures: two fingers tap to undo, three to redo, hold to pick a color. A second button for a tool of your choice while it is held |
| Menus | One search field: type "blur" or "mesh" and get it |

While you draw, everything but the picture folds away.

**What comes, and when.** All of it is on the list; the order is by what you need to finish a drawing.

| Wave | From Clip Studio |
|---|---|
| **1. Draw** | The brush engine below; your brushes; pencil, pen, marker, airbrush, watercolor, oil, blend, eraser; stabilizer; layers, folders, all blend modes, clip to the layer below, lock transparency, masks, reference and draft layers; lasso, wand, fill with "close gap"; move, scale, turn, mesh; straight and symmetry rulers; [hold to get a clean line or shape](https://www.clipstudio.net/en/functional_list_ver/) as in version 5; undo; saving after each stroke; PNG, JPEG, PSD |
| **2. Ink and comics** | Vector layers with "erase up to the crossing"; perspective and speed-line rulers; screentones; panels; balloons and text; correction layers; gradients; filters; recording of the drawing |
| **3. The large ones** | Pages of a whole comic, animation with timeline and onion skin, 3D figures and hands for reference |

### Your brushes

This is the part that decides whether it feels like Clip Studio, so the engine is built around it.

**What we know.** A brush exported from Clip Studio is a `.sut` file. It is [described](https://brushfactory.co/formats/sut) as an SQLite database with one column for each setting, and the columns differ between versions. Pictures of brush tips and papers can lie inside, and [one project notes](https://github.com/InfernalSugar/krayumi/issues/968) that some of them are stored encrypted.

**What we build:**

1. **A reader for `.sut` in Kravo**, small and only for reading. It works on the phone: you share the file with DrawnDay, and the brush is there.
2. **Every setting has a place in our engine**, in the same groups: size, ink and color mixing, anti-aliasing, brush tip, spray, stroke spacing, texture, watercolor edge, correction, start and end, color jitter. Each can follow pressure, tilt, speed or chance, with its own curve.
3. **An honest report for each brush:** what came over, what is only close, what is missing. No silent guessing.
4. **Brush tips:** read where they lie open. An encrypted picture stays closed: we do not break it. Tips that you made yourself you save from Clip Studio as a PNG and add with two taps.
5. **The proof:** you draw the same strokes in Clip Studio and save a PNG. Ours is laid beside it, and we tune until it is close. It will become *very similar*, not the same to the last point, since Clip Studio's own formulas are not public.

**A finger has no pressure,** but most good brushes need it. Since version 5 Clip Studio itself lets [speed drive size and opacity](https://www.clipstudio.net/en/functional_list_ver/). We do the same for all imported brushes: speed, plus pointed starts and ends, plays the part of pressure. With a pen, the real pressure takes over.

**Whose brushes.** Yours stay on your phone. They go neither into the public APK nor into the repository, unless you drew them yourself: brushes that come with Clip Studio or from its shop belong to others, and I could not find a clear permission to pass them on. The app ships with a set of our own, made for the same jobs.

### How we learn from Clip Studio

Closely, but **from the outside**. [Its license](https://vd.clipstudio.net/clipcontent/paint/eula/20201210_PAINT_EULA_EN.pdf) forbids reverse engineering (seen in a search extract), copied code would belong to somebody else, and Kravo takes own work only. What we use: its open manual, with a [page for every setting](https://help.clip-studio.com/en-us/manual_en/810_subtools/810_subtools.htm); your own brushes and test strokes; published papers; PSD as the bridge for whole pictures. Names, icons and looks are our own.

From this comes the **feature book**: a page for each feature with what it does, its settings, how it works on our phone, and its test. Agents build from the book.

### Finger first

| A finger has | So the studio does |
|---|---|
| A thick tip that hides the line | A small magnifier for fine work; an optional pointer a little above the finger |
| A shaky path | Clip Studio's stabilizer, and hold for a clean shape |
| A second finger, by accident or on purpose | Two fingers always move the page and never draw; a stroke just begun is taken back |

**How the engine works:**

- **A brush is data, not code:** a tip, a paper and a table of settings with curves. That is why imported brushes work at all, and why your own can be made on the phone.
- **Tiles of 256 × 256 points.** Empty tiles cost nothing. A full layer of 3000 × 4000 is 48 MB, so tiles that are not in use are compressed, and the app says how many layers the phone can hold instead of crashing.
- **Only the layer in use is worked on.** All layers below it are kept as one finished picture, all above as another (where their blend modes allow it).
- **One definition of each brush, in Kravo, two ways to run it** (L11). On the CPU: the reference, the same on each system and testable. On the GPU for large soft brushes, which the CPU is too slow for at 120 pictures a second. A stroke recorded with its pressure is a test: it must always give the same picture.
- **Undo keeps the old tiles** of each step, up to a limit of memory.
- **Drawing must feel direct.** Under 30 ms from finger to line; if the phone test shows more, Android's [front buffer](https://medium.com/androiddevelopers/stylus-low-latency-d4a140a9c982) shows the newest piece at once, with a small prediction ahead.
- It needs packed lists (L1): 4 bytes for a point, not 32.

**Nothing of today's diary goes away:** goals, streaks, best drawings, photos of paper and reminders stay, and every drawing from the studio lands in them.

## 10. Speed, memory, battery

**Measured for this plan** (one Xeon core at 2.1 GHz; expect a phone to differ):

| What | Result |
|---|---|
| Fill a 1080 × 2400 screen on the CPU | 1.3 ms |
| Blend over the whole screen | 7.1 ms |
| A button with soft round corners | 0.08 ms |
| Draw the 95 usual letters once from a TrueType file, 38 points high | 1.7 ms together |
| UI tree with 1,205 nodes: build, first layout | 0.7 ms, 0.5 ms |
| One label in it changes | 0.002 ms, at worst 0.37 ms (collector) |
| Most memory of that test | 14 MB |

**Not measured yet:** meshes, morphs, brushes and anything on a GPU.

The letter test checks speed and outlines; its line of text was spaced wrongly by a mistake in the test, so correct text is still to be shown (K2).

**Budgets.** Targets, checked on the phone at K5 and then by every package:

| | Target |
|---|---|
| Frame | 95 of 100 under 8.3 ms at 120 Hz; the program's part under 2 ms |
| Touch to picture | under 50 ms, drawing under 30 ms |
| Start to first picture | under 400 ms |
| Memory of the Kravo program | under 10 MB for an ordinary app, without open pictures; the studio has its own limit, set by the phone |
| GPU memory of KGP itself | atlas 1 to 4 MB, no layer unless needed |
| Added to an APK | under 300 KB (DrawnDay's whole APK is a 169 KB zipped download from CI today) |
| Idle | 0 frames, 0% CPU |
| Intro | First picture within 400 ms, no dropped frame, menu usable right after |
| EXE | One file, under 2 MB, window in under 200 ms |

**Battery rules:**

1. Draw only after a change. No timer runs without a reason.
2. Ask for a high refresh rate only while a finger moves or something glides; Android 15+ can [lower the rate by itself](https://developer.android.com/develop/ui/views/animations/adaptive-refresh-rate) when we let it.
3. Color each point once where possible. A round box is sent as a solid middle and thin soft edges, and solid parts are drawn first, front to back. This and related changes saved GPUI 47 to 81% of its GPU time in Zed's own tests. No full-screen layers without need.
4. Later, redraw only the changed area on the GPU ([partial update](https://developer.arm.com/community/arm-community-blogs/b/mobile-graphics-and-gaming-blog/posts/mali-performance-3-is-egl_5f00_buffer_5f00_preserved-a-good-thing)). Arm says this can cut energy and memory traffic radically for screens that mostly stand still.
5. Nothing runs in the background but the alarm that Android keeps.

## 11. Roadmap

Each package fits one focused agent session or a few, ends with something that can be checked, and leaves the apps working. Size: S, M, L.

**Part one: prove it**

| | Package | Size | Needs | Done when |
|---|---|---|---|---|
| **K0** | **The phone says yes.** *Mostly done:* DrawnDay opens on the Redmi Note 13 Pro 5G and its Kravo program answers | S, you | – | Still open: draw and keep a picture; does a reminder come the next morning; the Android version |
| **K1** | **Frame and CPU painter**, shapes and meshes; `png.kv`. *Built, see section 16* | L | – | A scene with every kind of shape becomes the same PNG on x86-64 and ARM64 |
| **K2** | **Letters and outlines.** TrueType, kerning, atlas; cutting any outline into triangles; lines and tubes | L | K1 | A page of text in three sizes and a wavy tube look right and are kept as pictures to match |
| **K3** | **DEX compiler** learns `float`, buffers and the OpenGL types | M | – | `android/tests.kv --names` accepts every new name; `dexdump` finds no fault |
| **K4** | **Android surface.** `surface.kv`, both shaders translated from Kravo (L11), touch, binary frames (L2) | L | K1, K3 | In the emulator a tap changes the button, and the picture matches the CPU painter within a small tolerance |
| **K5** | **Proof on your phone.** The 10 points of your first list and **one second of motion**: tubes that wave and become a button. Shows frame times, memory and touch delay, with a button to copy them | M | K0, K2, K4 | You send the numbers. They go into this file |
| **K6** | **The same as an EXE** (L8) | L | K1, K2 | One file opens a window on Windows and plays the same second |
| **K7** | **Decision** with the numbers: on Android two processes, or build L10 | S | K5 | Written down here with the reason |

**Part two: the platform**

| | Package | Size | Needs | Done when |
|---|---|---|---|---|
| **K8** | **KGP Motion.** Timeline, easing, springs, morphs, camera, masks, patterns, letters on a curve; outlines from SVG | L | K5 | An own 2-second intro in the style of your video plays without a dropped frame on phone and PC, and you like it |
| **K9** | **UI core in pixels.** Move `ui.kv` to the KGP repository; themes, light and dark; label, button, image, row, column, grid, scroll, long lists, all moving on springs | L | K5 | A list of 10,000 rows scrolls within the budget on the phone; all old tree tests pass |
| **K10** | **Input and access.** Text field and keyboard, slider, switch, choice, time, dialog, back, screen reader | L | K9 | Typing with accents and suggestions works; TalkBack reads and presses every control |
| **K11** | **Language:** L4 to L7, and `kravo build --for` | M | – (any time) | Examples in `SPEC.md` run the same in machine code, the small VM and translated; nothing old changes, but for L6 |

**Part three: DrawnDay**

| | Package | Size | Needs | Done when |
|---|---|---|---|---|
| **K12** | **Intro, start menu and diary screens**, beside the web version, behind a setting | L | K8, K10 | The feature checklist is ticked but for the studio and the photo screen |
| **K12b** | **Feature book** from Clip Studio's manual and your use of it; **brush reader** for `.sut` with the report. *The reader is built, not yet tried on a real file* | M | some of your `.sut` files | Each of your files gives a list of its settings, and you have marked what matters most |
| **K13** | **Studio engine:** brushes as data with all settings, color mixing, stabilizer, speed as pressure; tiles, layers, undo; CPU, then GPU | L, three times | K5, K12b | Five of your brushes look right to you beside Clip Studio's strokes; the delay under your finger is within the budget |
| **K14** | **Studio screen**, wave 1 of section 9 | L | K9, K13 | You make a whole drawing with it and would do it again |
| **K15** | **Photo screen, then switch over.** With an own JPEG reader and writer in Kravo, since an EXE cannot ask Android. Web pages go only after you used the new app for two weeks | M | K12, K14 | No WebView in the APK; the old diary opens unchanged; DrawnDay also runs as an EXE |
| **K16** | **After that, each on its own:** studio waves 2 and 3, motion editor, 3D files, Linux, web, Vulkan if measured to help | L each | K15 | Decided one by one |

K1, K3, K11 and K12b can be done side by side, later K8, K9 and K13.

**Releases.** By the rules in `CONTRIBUTING.md`, 0.6.0 is finished first (pull request 8 waits for you). Then, as a proposal: **0.7.0** is parts one and two, "Kravo has screens"; **0.8.0** is DrawnDay on it.

## 12. Risks

| Risk | How likely, how bad | What we do |
|---|---|---|
| Xiaomi's system stops the program or its reminders | Possible, medium | The rest of K0, then K5 |
| **Text**: Arabic, Hindi, emoji, Chinese fonts. Shaping is a large field of its own (a compact C library for it has [28,000 lines](https://pkg.go.dev/github.com/soypat/lefevre)) | Certain, medium | Own code for Latin, Greek and Cyrillic. For the rest the host asks Android for a picture of the words, behind the same interface |
| The phone's keyboard behaves differently on each phone | Certain, medium | A package of its own (K10), tested with several keyboards |
| Android ends the program's process | Possible, medium | Restart and restore; L10 removes it |
| Collector pauses | Possible, small to medium | Slots; measure at K5; then L9 |
| GPU drivers differ | Likely, small to medium | Two simple shaders, plain OpenGL ES 3.0 and 3.3 features, CPU painter as fallback |
| Too much at once; the framework never ends | Likely, **the worst one** | Each package ends on something usable. Controls are added only when an app needs them |
| The engine plays scenes, but nobody makes good ones | Likely, bad: it is the reason for KGP | One short scene done well at K8, judged by you; then import and the editor |
| Too much is taken literally from Clip Studio | Possible, bad | Feature book in our own words, own icons, names and brushes, no code or files of theirs |
| The studio never reaches Clip Studio, which has decades of work in it | Certain at first | Wave 1 has to feel *right*: brushes, layers, gestures. The other waves follow one by one |
| Imported brushes look different | Likely, bad | The report, the test strokes, tuning with you; brushes you use most come first |
| Windows calls back into Kravo, which the runtime does not allow today | Certain, medium | Its own package (K6), tried early |
| Features lost in the move | Possible, bad | Checklist, both versions side by side, old data untouched |
| Installing outside the Play Store gets harder in 2027 ([developer verification](https://developer.android.com/developer-verification)) | Coming, medium | Register the app id and key; `docs/ANDROID.md` has the ways |

## 13. How agents work on this

An agent knows nothing but the repository, so the repository must say everything.

1. **Read** `AGENTS.md`, this file, then only the files that the package names. Take the first package whose needs are met. One package at a time.
2. **Write the test that ends it first**, then the code.
3. **Look at the result.** `hosts/picture.kv` turns any screen into a PNG and its `semantics()` into text. Look at the picture before saying that it is right; never replace an expected picture just to get green.
4. **Measure, do not guess.** A change for speed comes with numbers before and after; one within the noise is dropped.
5. **Only Kravo, own work only.** No other language and no outside package in what ships. Published ideas and formulas are fine when named in a comment.
6. **Stop and ask** before adding a word to the language, dropping a feature, or changing stored data.
7. **Hand over** in this file: what is done, numbers, what failed, what nobody has checked, and the next step. Never claim that something runs on a phone that nobody tried.
8. In the KGP repository only constants and functions stand at the top of a file; state lives in models. That avoids the trap of L7.

A package can be given to an agent with one line: *"Read docs/PLAN.md and do package K1."*

**How the whole is checked**, in this order, for every package:

| Level | How | Where |
|---|---|---|
| Logic, layout, tree | `kravo test`, with the random-change test that `apps/lib/ui.kv` already has | Anywhere, seconds |
| Pictures | CPU painter to PNG, compared with the kept picture, on x86-64 and ARM64 | Anywhere, seconds |
| Android | Build the APK, start it in the emulator, tap by words with `android/device.kv`, compare a screenshot with the CPU painter | GitHub CI |
| Speed, memory, touch, battery | The numbers on the app's own screen, `dumpsys gfxinfo` and `dumpsys meminfo` | **Your phone only.** An emulator cannot answer this |

## 14. Beyond: one small native world

Each part makes the next one cheaper, and all of it is Kravo:

```text
Kravo (language, compiler)  ->  KGP (screens)  ->  DrawnDay (proves drawing, photos, reminders)
        ^                                                |
        |                                                v
   the phone builds its own apps   <-   Kravo Pocket (write, run, build and install on the phone)
```

The tool that makes an APK is a Kravo program itself. So with KGP, a phone could write, build and sign its own native apps without a PC, a Java toolchain or a web page. That is rare, and it is the best reason to keep every part small and our own. Kravo Pocket is already in `PLAN.md` (section G). Its editor, lists and dialogs come from K9 and K10.

## 15. Decisions for you

Each has a default, so nothing waits. Change any of them.

1. **Order:** finish 0.6.0, then KGP as 0.7.0. *(default: yes)*
2. **Intro:** full once a day, short at other starts, a tap skips it. *(default: yes)*
3. **Loops (L6):** give each turn its own variable. It changes what a few old programs do. *(default: yes, since buttons in lists need it)*
4. **Scripts:** own code for Latin, Greek, Cyrillic; Android draws the rest. *(default: yes)*
5. **Look:** a calm KGP theme of its own, with light and dark, rather than a copy of Android's. *(default: yes)*
6. **The name KGP** stays as the working name.

## 16. Where we stand

*1 January 2027.*

**KGP draws on Android without a web page.** `examples/first` is an app of Kravo alone: lines fly in, wave and become the menu, letters spring up, buttons answer like a string, a finger leaves a trail.

| | State |
|---|---|
| **K1** shapes | Built. `tests/pictures.kv` compares dot for dot, on x86-64 and ARM64 |
| **K2** letters | Built: `font.kv` reads TrueType fonts, `letters.kv` keeps each letter once. **Left:** cutting any outline into triangles |
| **K3** Android's types | Built in Kravo: `float`, touch, OpenGL. Each name was compared with Android's own list |
| **K4** Android surface | Built in Kravo (`Surface` in `android/host/host.kv`), started with `pages = "none"`. CI presses a button on an emulated phone, and the screen has to turn from dark to light |
| **K5** proof on the phone | The app is ready and shows its own speed. **Nobody has run it on a real phone yet** |
| **K8** motion | Begun: `motion.kv` has times with curves, springs, morphs and colors; `effects.kv` the effects below |
| **K9** pages | Begun: `stage.kv` brings the frames of `ui.kv` to life. It does in Kravo what DrawnDay's `painter.js` does for movement and touch, and `stage.app` makes an app of it. `ui.kv` came over from DrawnDay, which now takes it from here. **Left:** controls of its own, themes, and long lists that work out only what is seen |
| **K12b** brushes | The reader was tried on 15 brushes of the owner: names, all settings and the pressure curves are read, nothing unknown is left. None of them had a picture as its tip, so that part has only seen a file made for the test. What the second curve of a setting follows (tilt or speed) is not certain |

**Decided while building, and different from sections 3 and 4:**

- **Kravo works out every picture.** There were no slots that the painter moves by itself; since 2 January 2027 there are, see "Pages that change" below. One picture of the first app takes 0.6 ms on one Xeon core, 99 of 100 stay under 1.7 ms, and the program needs 14 MB, the same after 20,000 pictures. So any movement that can be written in Kravo works, and the phone's side stays small. If the phone shows pauses, slots come back.
- **Pictures cross as text** (base64). It did matter: a page of DrawnDay was 100 KB with each picture. Now about 3 KB cross while something moves.
- **The two programs for the graphics card are still written in the driver's language** (`gpu.kv`), until L11. That is the one exception to "only Kravo".
- **L1** (packed lists) moved to K13.

**Known gaps:** the edges of meshes are hard on the graphics card (the painter in Kravo smooths them); a screen reader sees nothing of a KGP app (K10); a second finger is not heard; text has no kerning, as in DrawnDay.

**The emulator's old graphics engine** (`-gpu swiftshader_indirect`) clears the screen and then leaves out every shape, without an error. `swangle_indirect` and `lavapipe` draw all of them. Single calls worked there, and the exact reason was not looked for. If a real phone stays black, begin there.

**A mistake worth knowing:** the first version of `tests/pictures.kv` drew its expected picture anew before it compared, because `kravo test` also runs the top of a file. So it could not fail. Expected pictures are now written only with `-- new`.

**`stage.kv` was compared with `painter.js`** (1 January 2027). DrawnDay's own screens, with a diary of 50 drawings, and a random finger gave 24 walks of 203,000 steps, and 6 walks of 34,000 for somebody who wants no movement. Both were asked after each step: the place, size, strength and edges of every group, how far each list is, what was pressed, each slider, the blades. They agree within a hundredth of a point. Five faults put in on purpose were all found. Two things are different: there is one finger, and the first of several movements that a page began late is not caught up. What a screen reader is told, typing, and pictures are not in it.

**What a picture of a moving list costs** (one Xeon core, 322 shapes): 0.01 ms for the stage, 0.20 ms for the list of shapes and 0.25 ms to write it as text. The list took 0.60 ms until lines of text were kept as they were set out. DrawnDay's own screens cost more: 530 shapes take 0.67 ms, 1 in 20 pictures 1.5 ms, and a page whose letters are all new 30 ms, once.

**Effects** (`effects.kv`) change the whole finished picture, as After Effects does: glow, blur, color split, water, grain, mosaic, color tone, light rays, zoom, a shock ring, printed dots and a torn tape are ready, and an app can hand in a program of its own. They run in up to seven steps, and a picture without effects costs nothing extra. An own one is written in the driver's language (GLSL, close to HLSL) until L11. **Left:** effects on one thing instead of the whole screen, masks, and an own picture as input. The painter without a graphics card leaves them out.

**The opening of Drawnday** lives in DrawnDay itself now (`native/intro.kv`, 2 January 2027), written anew after the owner's brief of that day: 3.2 seconds, and then its last picture becomes the home page within 0.6 seconds, because "day" of the name flies into the end of today's weekday. KGP got what it needs: letters that are turned, leaned and stretched as shapes (`letters.turned`), `ui.art` for pictures made of free shapes, `stage.again`, which lets a page come as if for the first time, and `.drift`, a movement too slow to notice that costs about 11 small pictures a second and rests 20 seconds after the last touch. The first drafts, `examples/intro` and the thin pen `pen.kv`, are gone; git has them.

**Scenes, as in After Effects and Alight Motion** (`scene.kv`, 2 January 2027; the owner's idea). Everything is a layer, and a layer has two parents: the one it hangs on (`under`), and the camera that sees it.

| In After Effects | Here |
|---|---|
| Parent, null object | `.under("rig")`, `scene.null("rig")` |
| Turning with the parent (local) or not (global) | nothing to say, or `.level()` |
| Auto-orient, look at, toward camera | `.aims("moon")` on the glass, `.looks("eye")` in space |
| Camera, camera on a null, cut | `scene.camera("eye").under("rig")`; two cameras that `.lasts(...)` one after the other |
| 2D layer above a 3D scene | `.fixed()` |
| Keys with easing, expressions | `[[0, 0], [900, 90, "swing"]]`, a function of the time that can ask for `place_of` and `turn_of` |
| Anchor point, in and out, moving a layer in time, precomposition | `.middle`, `.lasts`, `.later`, `scene.inner` |

It gives plain items for `ui.art`, so a scene can lie in any page, and the card draws it as it draws everything else. Pictures can lie on turned plates now (`"skin"` in `gpu.kv`). `examples/scene` takes 1.3 ms of one Xeon core for a picture, 2.0 ms at most for 95 of 100, with 496 shapes. **Left:** masks and mattes between layers, effects on one layer, blend modes, smooth edges of turned pictures (until the card draws four samples for each dot), layers that cut through each other, work saved for layers that stand still, and the opening of Drawnday written as a scene. Then an interface is made once as layers, and the program behind it only fills them: a button, a page and a film are the same thing.

**The style, from those videos.** It holds for the new DrawnDay too:

- *Rhythm.* Slow, then very fast, then a long glide (`"swing"` in `motion.kv`). A cut falls where the movement is fastest. A hit dies away in about a third of a second. Nothing moves evenly, and the camera never stops dead before the end.
- *Letters.* Instrument Sans everywhere (the owner's choice, 2 January 2027): 400 for text, 500 for labels and ways, 600 for headings, 700 seldom. Ordinary writing in place of capitals. Large words come out of a mask or as cut strips.
- *Calm.* Few things on a screen, much room, thin lines instead of filled boxes. What is chosen stands in brackets and shines. Each button says in a small line what it does, so that a newcomer needs no help.
- *Turning.* Every screen has a form for upright and for lying phones, and follows the phone when it is turned.

**An app has the whole screen** since Kravo's `["edges"]` line: it draws under Android's bars, `ui.SCREEN.edges` says how much they cover, and `bars` in an answer to `draw` makes their symbols dark or light. Before Android 11 it still stands between the bars.

**All fingers, the pen, turning, and being away** (`surface.kv`, 1 January 2027). An app may now hear of every finger and of the pen: its tool, tilt and pressure, and each place between two pictures, which a round line needs. Buttons still hear only the finger that came first. When nobody sees the app it is told, so that it can keep what must not be lost, and nothing is drawn; when it is seen again it is told too. Turning the phone keeps all shaders and letters on the graphics card. The check on Android's own phone turns an app, leaves it and comes back. That machine has no pen and sends one finger, so pen and several fingers are tested only from written lines, and nobody has tried them on a phone.

**Pictures on the surface** (`pictures.kv`, 1 January 2027). `ui.picture(FILE)` shows a JPEG, PNG or WebP among the app's own files, filling its box or whole in it, with a leaning cut if wanted. Android reads the file away from the thread that draws, and until it is there the place has a color. Small places get a small version (480 dots), large ones 1600. All pictures together may take 32 million dots, about 170 MB; what was not seen for the longest time goes first. `forget` in a frame says that a file has changed. The check on Android's own phone opens a page and measures the picture on it. **Not done:** how a camera was held is not read from the file, which DrawnDay does not need because it saves its photos upright; a large picture is handed to the card even during a movement, and nobody has measured what that costs on a phone; on the CPU (`paint.kv`) a picture is still its color.

**Android's services** (`surface.kv`, 1 January 2027). An app hears the clock on the wall, how large the user wants letters, whether no movement is wanted and whether reminders are allowed; it can be woken after a time (`wake`), and `asks` for a photo, a file, reminders, sharing, saving outside of the app, a link, and words or a time that the user types. Those are typed in a window of Android's, with its keyboards and its screen reader. A field drawn by KGP itself is still to come (K10).

**DrawnDay runs on this surface** (`native/` in its repository, 1 January 2027): home, month, week, best, one drawing, settings, the photo, reminders, copies, backup and restore are the same Kravo code as in the released app, without a page, and without JavaScript. It is a second app beside the released one. It has the new look: Instrument Sans, lines and brackets, a switch for motion graphics, each way with a small line that says what it does, and a page of its own for a turned phone. A check on Android's own phone presses, turns, types, chooses a photo, and brings a deleted diary back from a backup. **Missing there:** the studio (K13, K14), moving the corners of a photo (K15), brush files, the notice of a newer version, and a screen reader (K10). It changes over when nothing is missing. **Nobody has tried it on a real phone.**

**Words that move keep to whole dots** (2 January 2027). Each letter was kept at four places between two dots, so a page that slid in needed every letter four times; on a page with much text the card for letters ran over and was filled anew with each picture. On one Xeon core, settings coming in took 19 ms of program time in the middle and 46 ms at most; now 2.3 ms and 17 ms.

**Pages that change** (2 January 2027, after the owner found switching slow). Each picture of a movement sent every shape of both pages anew. Now the card keeps the shapes (`gpu.kv`, "what the card keeps"), each with the number of its group, and a picture is a small table of the groups: place, size, strength, edges, and what a finger is on. A new page is added behind what is there, once. A line that draws itself has room for all of it from the start. While nothing moves, the app names the pages that may come next, and their letters are made and sent a few at a time (`soon` of `surface.kv`, `look_ahead` in DrawnDay). Measured with DrawnDay's pages on one Xeon core, from home to the diary:

| | Before | Now |
|---|---|---|
| One picture on the way, in the program | 2.0 ms | 0.4 ms |
| What crosses for it | 100 KB | 2 KB |
| What crosses for the whole way | 3.2 MB | 0.12 MB |
| The first picture of a page that was never seen | 11 to 36 ms | 2.6 to 3 ms |
| How often each dot is painted on the way | 9 to 10 times | 3 to 5 times |
| and at rest, while the ground drifts | 4.9 times | 2.2 times |

The last two rows come from leaving out what nobody can see: everything under a ground that covers the glass, which on the way was the whole page before, and the same ground painted again over itself. On Android's emulated phone, which paints with its processor, one switch took 936 ms of work before and 563 ms with the kept shapes alone; that machine was also slower at everything else in the first run, by about a third, so part of the difference is not ours. Painting less changed nothing there that can be measured: 571 ms (the released app in the same runs: 1866, then 1777 ms). Whether it helps, a phone has to show.

**Pages that change like a film** (2 January 2027, after the owner tried it on a phone, found it smooth and asked for more movement). Three things are new in a motion: `zoom`, a camera that comes closer, `push`, what becomes of the page behind (aside, smaller, darker, and back again when what covered it goes), and blades without a color, which are gaps through which the page before is seen. A page before stays visible also when something else changes meanwhile. In DrawnDay each part of a page then comes by itself. It costs more, because two pages are really seen now: each dot is painted 4 to 4.8 times on the way (3 to 4.6 before), and a picture takes the program 0.5 to 0.9 ms instead of 0.4. It was 5 to 7.3 times until the blades became thick lines instead of boxes as wide as the glass, and until the ground of the page before, which lies on the same color, was left out. Nobody has tried this version on a phone yet.

What comes out was compared with the way before: pages at rest are the same, apart from the JPEG they were kept in. Words keep to whole dots downward too now, which moved one list in `tests/moments.png` by one dot. This needs the Kravo whose host takes the new `draw`. **Not done:** a page in which a line grows is still worked out in full for each picture, though little of it crosses; nobody has tried it on a real phone.

L1 is there: `bytes(n)` in Kravo makes a list with one byte for each number. 16 million of them need 3 ms and 15 MB where a usual list needs 65 ms and 248 MB, and mixing them goes three to four times as fast. Nothing in KGP uses it yet.

The program of Drawnday-next grew by about 0.4 MB for each kind of phone with the kept shapes: the types of `Stage`'s functions got wider, so the compiler makes more copies of them. Looked for and not found: one change that does it alone.

The released app's studio got three things on 2 January 2027 that this engine must do as well: opacity for the eraser that holds for a whole stroke, erasing with any brush, and clipping a layer.

### The sheet to paint on (K13, begun 2 January 2027)

`studio/sheet.kv` holds a drawing and paints on it, in Kravo alone. Tiles of 64 by 64 dots, each a list of bytes; a tile on a layer is never changed but made anew, so a step back only puts the old one there again, and empty parts need no memory. A stroke is gathered for itself and goes onto its layer when it ends. So the opacity holds for a whole stroke, for the brush and the eraser, and any brush can erase. There are layers with opacity, clipping to the layer below (also while that one is erased), a locked shape, hard and soft round tips, size and flow by pressure, and undo and redo of strokes.

| On a PC, a sheet of 1500 by 2000 | |
|---|---|
| One point of a pen of 14 dots | 0.01 ms |
| One point of an airbrush of 180 dots | 0.15 to 0.19 ms |
| A large stroke of it goes onto its layer (125 tiles) | 3 to 4 ms |
| One tile as it looks, with its layers | 0.03 to 0.04 ms |
| A step back | 0.01 ms |

Looked at: a pen, an airbrush, a layer clipped to it and half an eraser through both. **Not there yet:** tips and grains from pictures, scatter, smudge, the 16 other blends, steps back for what is done to layers, choosing and moving a part, and above all the way to the screen: no finger has painted on it, and no phone has run it.

**Next:** the changed tiles go to the graphics card (`news` names them), a page of the studio in Drawnday-next with one pen, tried on the phone for its delay; then layers, the released app's brushes, undo. **Needed from the owner:** `Drawnday-next.apk` with its opening tried on the phone: whether they are smooth, and whether the new look is right.
