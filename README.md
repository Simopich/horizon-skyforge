# SkyForge: Horizon

A live-tested **71-mod sandboxed WebAssembly (`mod.wasm`)** Skyblock modpack for **Horizon (`26.4.1`)**, featuring **256 quests across 8 chapters**, custom synergistic **LootBags** tables, team-synced progression, Prestige perks, and zero native mods to compile.

> **Inspiration & Attribution:** *SkyForge: Horizon* is an independent original modpack **inspired by [SkyFactory 4](https://www.curseforge.com/minecraft/modpacks/skyfactory-4) by DarkPacks**. It contains no upstream scripts, configs, code, or textures from SkyFactory 4 and is not affiliated with DarkPacks or Mojang/Microsoft.

## Highlights

- **71 curated pure-WASM mods** (`60` server/both + `11` client-only) — zero native-code compilation, zero Farmer's Delight add-ons without FD, zero refused/broken mods:
  - **20 first-party Skyblock core mods:** `skyblock_islands`, `forgiving_void`, `twerking`, `fast_leaf_decay`, `sky_orchards`, `botanypots_wasm`, `exdeorum`, `cobblegen`, `snad`, `simple_drawers`, `trashcans`, `mob_grinding_utils`, `lootbags`, `torchmaster_wasm`, `elevator`, `sky_gadgets`, `progression_book 0.2.0`, `compact_machines 0.2.0`, `chance_cubes`, `hostile_neural_networks`.
  - **15 major tech, storage, RPG & villager mods (`26.4.1`):** `ae2_horizon`, `metaae2`, `energizedpower`, `metapower`, `extendedcrafting`, `metamachines`, `metabees`, `metaseeds`, `metamobs`, `iron_chests_next`, `compact_blocks`, `apotheosis`, `metaapotheosis`, `metagear`, `villagers_in_a_box`.
  - **4 server/dual QoL mods (`26.4.1`):** `jei_horizon`, `gearbox_veinminer`, `chunkmap`, `autopickup`.
  - **21 content-only Skyblock, endgame & building mods (`26.3`, verified on `26.4.1`):** `vastores`, `vastunify`, `vastdepths`, `vastcompressed`, `vaststar`, `silentgems`, `cratedelight`, `flesh_to_leather`, `netherstarrecipe`, `silk_spawners`, `salvage`, `simplylight`, `additional_lights`, `factory_blocks`, `xtonesreworked`, `mcwdoors`, `mcwfences`, `mcwpaths`, `mcwtrpdoors`, `betterfortresses`, `betterendisland`.
  - **11 client-only visual/QoL mods:** `appleskin_plus`, `ench_desc`, `inventory_hud_next`, `item_scroller`, `particlerain`, `pickupnotifier_port`, `rarity_tooltips`, `realistic_drops`, `shulkerboxtooltip_hzn`, `smooth_swapping`, `zoom`.
- **256 quests across 8 chapters (`679 PP` total)** in `overrides/config/progression_book-quests.toml`, powered by **`progression_book 0.2.0`** (512-bit quest graph, scrollable chapter sidebar, pannable canvas, `AllItems`/`AnyItem`/`CompletedQuests` goals, 12 Prestige perks across 2 pages, and multiplayer `/qteam` sync).
- **Custom synergistic LootBags tables** (`overrides/config/lootbags-tables.json` + `lootbags-server.toml`): boosted mob drops (`14%` hostile / `28%` strong / `100%` boss) and rewarding cross-mod loot across all 5 tiers — including `slime_ball`, `slime_block`, **`sky_gadgets:slime_boots`**, **`sky_gadgets:slime_sling`**, **`sky_gadgets:angel_ring`**, `exdeorum` meshes/mechanical machines, `mob_grinding_utils`, `compact_machines`, `chance_cubes`, `hostile_neural_networks`, `ae2`, `energizedpower`, `apotheosis`, `extendedcrafting`, `metabees`, `metaseeds`, and more!
- **Safe Chance Cubes default** (`overrides/config/chance_cubes-server.toml`): `enable_griefing = false` so an unlucky cube will not erase your starter void island.

## Mods Intentionally Excluded During Live Testing

- `essence_crops` — refused by Horizon `a397cae` (`Backend::level_mod_forced_chunks` API mismatch; needs upstream SDK rebuild).
- `trinketlantern` — depends on `trinkets ^0.4` (`native-mod`, would break pure-WASM zero-compile).
- `transmuta` — hit Horizon's 100 ms WASM epoch deadline during startup recipe-graph evaluation on large packs.
- `gearbox_waila`, `agritechtwo`, `infinity_nexus_*`, `clumps`, `right_click_crops`, `grappling_hooks` — trimmed to keep server startup RAM comfortably under 8 GB on typical hosts (steady state ~1.8 GB, `20.0 TPS`).
- `ends_delight`, `nethersdelight`, `oceansdelight` — require Farmer's Delight (not installed).
- `betterstrongholds`, `projectmach`, `rustmotes`, `snaplook`, `betterpingdisplay`, `totemcounter`, `armored_elytra`, `advancement_banners`, `loot_beams_glow`, `dmyxs_mob_health_bars` — trimmed as redundant or out-of-scope for Skyblock.

## How to Install the Local Test ZIP

1. Extract the ZIP into your Horizon instance directory (or copy `horizon-mods/` and `config/` into your Horizon game/server directory).
   - For a **dedicated server**, skip the 11 client-only mods listed in `client-only-mods.txt` (they are placed inside `client-only-mods/` inside the ZIP for convenience!).
2. Start Horizon (`26.4.1`) and create a world (or run `/island create` once joined to generate your Skyblock island and 13-item starter chest!).
3. Right-click your **Progression Book** to open all **8 chapters / 256 quests** (or use `/qteam create <name>` to play in a team!).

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

MIT for modpack manifests, quest definitions, configs, and generator scripts. Each bundled mod retains its own license and author attribution in the Horizon registry.
