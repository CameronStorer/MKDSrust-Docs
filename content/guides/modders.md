# Modders: build and explore
<!-- Modders -->

Start with the vanilla game, then make one change at a time. [Current status](status.md) distinguishes working features from experiments.

## The game and its F10 menu
Download the [latest release](https://github.com/CameronStorer/MKDSrust/releases/latest), start `MKDSrust` and choose your clean, self-dumped USA AMCE revision 0 ROM. The first build needs internet, about 5 GB of disk (the build cache, 2-3 GB of it, can be cleared in F10 > System) and several minutes; 8 GB RAM is recommended. The game opens when it is done, and later starts open it directly.

Press **F10** in the game for graphics, controls, controller, audio, saves and the **Mods** tab. Built-in mods (Widescreen, Camera, Couch split screen, Local network play, Online play) apply the next time the game starts. Saves can be imported and exported there; an import keeps a backup of the save it replaces.

An install keeps the built game in `Game/`, saves in `Saves/`, and everything technical (settings, toolchain, build cache, the copy of your ROM, `logs/build.log`) in `System/`.

## The readable source
~~~powershell
MKDSrust --readable-source C:\mkds-source
~~~
writes the Rust generated for your copy of the game, with real function and field names, plus its assets, without touching the game build. Read its `README.txt` first and use `tiers.csv` to find an address, tier, Rust name and crate. T0 is the exact register translation; T1 raises it into locals and structured control flow; T2 adds inferred types and fields; T3 denotes native, plain-Rust replacements. Never distribute these ROM-derived outputs.

## Build from source
For working on MKDSrust itself (Rust 1.96.0; Windows MSVC builds also need Visual Studio C++ Build Tools):
~~~powershell
cargo build --release --locked --manifest-path launcher/Cargo.toml
.\launcher\target\release\MKDSrust.exe
~~~
`MKDSrust --prepare --rom=<file>` builds without a window (RecompLauncher's setup step). Script alternatives (`build.bat`, `play.bat`, `build.sh`, `play.sh`) remain in the repository; see the [upstream instructions](https://github.com/CameronStorer/MKDSrust/blob/main/README.md#instructions).

## Find a function or structure
Search the site's Function explorer by address, meaning or area; it is a research inventory, not the whole-program count. In your generated `tiers.csv` look up the matching address and Rust symbol. In the checkout, search `dictionary/functions.csv` by address; hand-refined `sdk_functions.csv` and `game_*.csv` override filled fields in filename order. Do not edit the exported `functions.csv` by hand.

Find structures in `dictionary/structs.csv`, fields in `fields.csv`, access sites in `field_uses.csv` and roots in `globals.csv`. Follow address and field-offset evidence rather than assuming a name is correct. A name ending in `_maybe` is uncertain.

Next: [make your first mod](first-mod.md), [replace textures](textures.md), [modes and native switches](modes.md), and [verify a change](verify.md).

Sources: [README](https://github.com/CameronStorer/MKDSrust/blob/main/README.md), [dictionary reference](../sources/dictionary.md).
