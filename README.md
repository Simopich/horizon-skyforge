# SkyForge: Horizon

A full **95-mod sandboxed WebAssembly (`mod.wasm`)** Skyblock modpack for **Horizon (`26.4.1`)**, featuring **256 quests across 8 chapters**, team-synced progression, Prestige perks, and zero native mods to compile.

> **Inspiration & Attribution:** *SkyForge: Horizon* is an independent original modpack **inspired by [SkyFactory 4](https://www.curseforge.com/minecraft/modpacks/skyfactory-4) by DarkPacks**. It contains no upstream scripts, configs, code, or textures from SkyFactory 4 and is not affiliated with DarkPacks or Mojang/Microsoft.

## Highlights

- **95 curated WASM mods** — all **20 first-party Skyblock core mods** + **46 `26.4.1` registry mods** + **29 `26.3` Skyblock/building/QoL WASM mods** (zero conflicts, zero native-code compilation).
- **256 quests across 8 chapters** (`overrides/config/progression_book-quests.toml`), powered by `progression_book 0.2.0` (dynamic 512-bit quest graph, scrollable chapter sidebar, pannable canvas, `AllItems`/`AnyItem`/`CompletedQuests` goals, 12 Prestige perks, and multiplayer `/qteam` sync):
  1. **Age 1: SkyForge** (44 quests) — Starter tree, Crook, Silkworm, Twerk It, 10 Sky Orchards trees & ambers, Cobble Gen, Ex Deorum Hammers/Sieve/Barrels/Crucibles/Witch Water, Obsidian & Diamond.
  2. **Age 2: Farming & Orchards** (30 quests) — Botany Pots, Hopper Pots, Agritech, Snad, Dreadful Dirt, Mob Fan, Mob Masher, Absorption Hopper, XP Tank & Tap, MetaSeeds.
  3. **Age 3: Storage & AE2** (32 quests) — Iron Chests Next, Simple Drawers + upgrades, Trash Cans, Crate Delight, LootBags automation, full Applied Energistics 2 & MetaAE2.
  4. **Age 4: Power & Tech** (36 quests) — Energized Power, Ex Deorum Mechanical Hammer/Sieve, MetaPower, Infinity Nexus Cables & Miner, full Hostile Neural Networks (14 mob models & bosses).
  5. **Age 5: Enhancement & Gear** (30 quests) — Slime Boots/Sling, Angel Ring, Elevator Mod, Mega Torch, Grappling Hooks, Wearable Lanterns, Apotheosis & MetaApotheosis, MetaGear, ProjecT MACH.
  6. **Age 6: Exploration & Bosses** (28 quests) — Compact Machines (`3x3`/`5x5`/`7x7` + cross-dim tunnels), Nether, Wither, End Cake, Ender Dragon, Elytra, LootBags tiers, Chance Cubes, Villagers in a Box.
  7. **Age 7: Bees, Seeds & EMC** (26 quests) — MetaMachines, MetaBees, MetaMobs, Essence Crops, Silent's Gems, Vast Ores, Vast Depths, Transmuta (EMC alchemy).
  8. **Age 8: ALLTHETHINGSOMGLOL** (30 quests) — Vast Compressed (`I`→`IX`), Extended Crafting (`3x3`→`9x9` + Ultimate Singularity), Creative Items/Power/Gem/Cage/Seed, Vast Star, Crown of Creation, 240-quest finale!

## Notes on SkyFactory 4 Mod Count

Original *SkyFactory 4* (Minecraft `1.12.2`) bundled ~200–215 jars, roughly half of which were Forge libraries, coremods, and tiny tweaks. On Horizon `26.4.1`, the entire WASM mod registry currently hosts **168 `kind = "mod"` projects** in total (83 on `26.4.1`). *SkyForge: Horizon* packs **95** compatible, non-overlapping WASM mods — covering virtually every major gameplay role of SF4 while staying 100% sandboxed and cross-platform.

## Rebuilding

```sh
python3 tools/generate_quests.py   # Validates all 256 quests & item IDs, writes TOML
python3 tools/build_modpack.py     # Pins SHA-256s from index.json, builds dist/*.hpack
```

## Pending Registry Prerequisites (before public `.hpack` PR)

- `progression_book` `0.2.0` (built locally, ready to publish)
- `chance_cubes` `0.1.0` (open PR `#4472`)
- `hostile_neural_networks` `0.1.0` (open PR `#4473`)

## License

MIT for modpack manifests, quest definitions, and generator scripts. Each bundled mod retains its own license and author attribution in the Horizon registry.
