# Frequently asked questions
<!-- Start here -->

## Is MKDSrust an emulator?
No CPU is emulated during play: the game's code is translated to Rust before you play and compiled for your computer. The DS hardware around it (graphics, sound, timers) is still modelled, and parts of that model are being replaced by native code where it is faster. A reference interpreter remains for tests.

## Do I need to install anything?
No. MKDSrust downloads its own Rust compiler and its version's precompiled runtime on the first build. No Visual Studio, no Rust install, no Linux packages.

## Will it ask for my ROM every time?
Once. MKDSrust keeps a copy of your dump in its `System` folder and rebuilds from it after updates.

## Where are the settings?
In the game: press **F10** (or Esc for the pause menu; on a controller press the right stick in). Graphics, controls, controller, audio, saves (import, export, an unlock-all test save) and the built-in mods are there. The game starts vanilla.

## Can I play with friends?
Split screen for 2-4 players on one PC (Couch, experimental), local network play between PCs and Steam Decks (groups are found automatically; two games on one PC find each other too), and online play through WiiLink WFC. Switch them on in F10 > Mods. Real DS consoles can join only online: a DS's local wireless is a radio protocol, not a network connection.

## Is the source fully readable now?
All 12,736 functions have generated Rust with real names for 99.5% of the in-scope ones, written with `MKDSrust --readable-source <folder>`. Much of it still works through a simulated CPU and memory bus; making it plain Rust is ongoing, where it pays first (speed, then moddable systems). See [status](status.md).

## Where is the ROM or ready-to-play download?
Neither is supplied. Own the game, dump your cartridge lawfully and build locally. Do not share ROMs, extracted files, generated game source or built games.

## What platforms and copies work?
The supported ROM is clean USA AMCE revision 0. Windows 10/11 and Linux x86_64 (including the Steam Deck) are released; macOS is untested. Android is in progress.

## Does it run on older PCs?
Better since 2.0.1: the DS work behind each frame takes well under half the time it did in 2.0.0. Four-player split screen runs four copies of the game, so it needs the most.

## What should a bug report include?
OS, error text, what you did, and `System/logs/build.log` (build problems) or `Game/logs/game.log` (game problems). Do not attach ROMs, assets, generated source or built games.

Sources: [README](https://github.com/CameronStorer/MKDSrust/blob/main/README.md), [release notes](https://github.com/CameronStorer/MKDSrust/releases).
