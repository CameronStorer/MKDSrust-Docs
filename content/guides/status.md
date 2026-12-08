# Project status
<!-- Start here -->

Reviewed **2026-12-08**, MKDSrust **v2.3.1**. This page is the current summary; source reports keep their dated measurements and may describe earlier stages.

MKDSrust's goal: **play Mario Kart DS natively on PC, and mod it.** One program builds the game from your own dump once, then opens it like any other game.

| Part | Status |
|---|---|
| **Recompilation** | ✅ Complete. All 12,736 functions (ARM9 and ARM7) are translated to Rust; no interpreter in the game path. Exact mode matches the DS frame for frame. |
| **Decompilation** | ✅ Complete in scope: 9,446 of 9,496 in-scope functions (99.5%) are named and every pointer argument is typed. ARM7 code (replaced by native services) and the online code are out of scope. |
| **PC release** | ✅ v2.3.1 for Windows 10/11 and Linux x86_64 (also SteamOS on the Steam Deck). Asks for the ROM once, builds with a precompiled runtime (no Visual Studio, Rust or system packages), and rebuilds after updates from the copy it kept. Settings, controls, saves, mods and (since 2.2.0) 30 achievements read from your own save are in the game's **F10** menu. Also available through [RecompLauncher](https://recomplauncher.com/game/mkdsrust). |
| **Built-in mods** | ✅ Widescreen (16:10, 16:9, 21:9, map overlay, Combined layout), Camera (zoom, rear view), Local network play, Online play (Nintendo WFC through WiiLink WFC). 🧪 Couch: split screen for 2-4 players (experimental). All off by default. |
| **Performance** | ✅ Since 2.0.1/2.0.2 the DS work behind each frame takes well under half the time it did in 2.0.0 (reference race: 74.5 s of computing in 2.0.0, about 31 s now), with identical gameplay and sound. |
| **Readable Rust** | 🟡 In progress, speed first: generated code now reaches the game's memory directly, 269 functions no longer receive the memory bus at all, and four kart-physics functions exist as plain Rust (opt-in, `MKDS_NATIVES=gameplay`). `MKDSrust --readable-source <folder>` writes the Rust generated for your copy with real names. |
| **Android** | 🟡 Experimental since 2.1.0: the Android builder download (since 2.3.1; also in the Windows and Linux downloads), `build-android.bat` / `build-android.sh`, makes the app for your own phone from your dump (MKDSrust's own Rust; Google's Android compiler downloaded once after you agree to its license), then install it over USB or Wi-Fi. Runs on the Android emulator; real-phone reports welcome. [Guide](https://github.com/CameronStorer/MKDSrust/blob/main/docs/ANDROID.md). |
| **Verification** | Every change keeps the reference race identical: the same finish frame, inputs, telemetry, 38 screenshots and byte-identical sound. |
| **Toolbox** | ⏸ Paused (the visual editor for characters, karts and tracks). |
| **Mod hub** (uploads, accounts) | ⏸ Parked; [mkdsrust.com/mods](https://mkdsrust.com/mods) lists the curated `Mods/` folder instead. |

## In progress and next
1. **Android and polish**: real-phone testing, controller and Steam Deck checks, split screen on real controllers.
2. **Readable Rust where it pays**: 2.3.0 generates 10,112 functions as plain Rust (typed parameters, real calls, no simulated processor; 4,978 in 2.2.1), with identical races. Next: fewer registers passed around, then the systems people mod (karts, items, physics, menus), organised by game system.
3. **Nintendo 3DS** (after readable Rust): a homebrew 3DS build from your own ROM.
4. **Nintendo Switch** (after the 3DS): a homebrew Switch build from your own ROM.

These are **planned or in progress, not finished**.

## Platform limits
Windows and Linux are released and play the reference race frame for frame alike. The Steam Deck runs the Linux build. macOS has a build path but no validation run.

## Keep this page current
Update the date and source revision, then the table and next-work list. Read newer evidence before repeating older plan status. Keep each measurement's route, mode and limits. Sync reviewed reports, build and run tests before publishing.

Evidence: [README](https://github.com/CameronStorer/MKDSrust/blob/main/README.md), [release notes](https://github.com/CameronStorer/MKDSrust/releases), [commit history](https://github.com/CameronStorer/MKDSrust/commits/main/), [Block 5 plan](../sources/BLOCK5_PLAN.md).
