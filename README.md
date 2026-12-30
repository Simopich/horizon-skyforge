# SkyForge: Horizon

> **Early Alpha / Experimental:** *SkyForge: Horizon* (`0.1.0-alpha`) is an early alpha release. Quest balancing, LootBags rewards, and mod selection may change rapidly. Please report bugs, crashes, or progression blockers in [Issues](https://github.com/Simopich/horizon-skyforge/issues).

A live-tested **70-mod sandboxed WebAssembly (`mod.wasm`)** Skyblock modpack for **Horizon (`26.4.1`)**, featuring **256 quests across 8 chapters**, a selectable **`Skyblock (Void)`** world preset, custom synergistic **LootBags** tables, team-synced progression, Prestige perks, and zero native mods to compile.

> **Inspiration & Attribution:** *SkyForge: Horizon* is an independent original modpack **inspired by [SkyFactory 4](https://www.curseforge.com/minecraft/modpacks/skyfactory-4) by DarkPacks**. It contains no upstream scripts, configs, code, or textures from SkyFactory 4 and is not affiliated with DarkPacks or Mojang/Microsoft.

## Highlights

- **70 curated pure-WASM mods** (`60` server/both + `10` client-only) — zero native-code compilation, zero Farmer's Delight add-ons without FD, zero refused/broken mods:
  - **20 first-party Skyblock core mods:** `skyblock_islands 0.2.0` (`Skyblock (Void)` world preset), `forgiving_void`, `twerking`, `fast_leaf_decay`, `sky_orchards`, `botanypots_wasm`, `exdeorum`, `cobblegen`, `snad`, `simple_drawers`, `trashcans`, `mob_grinding_utils 0.1.1` (3D wall-mounted XP Tap), `lootbags`, `torchmaster_wasm`, `elevator`, `sky_gadgets`, `progression_book 0.2.1` (16×16 required item icons & JEI tooltips), `compact_machines 0.2.0`, `chance_cubes`, `hostile_neural_networks`.
  - **15 major tech, storage, RPG & villager mods (`26.4.1`):** `ae2_horizon`, `metaae2`, `energizedpower`, `metapower`, `extendedcrafting`, `metamachines`, `metabees`, `metaseeds`, `metamobs`, `iron_chests_next`, `compact_blocks`, `apotheosis`, `metaapotheosis`, `metagear`, `villagers_in_a_box`.
  - **4 server/dual QoL mods (`26.4.1`):** `jei_horizon` (`R` recipes, `U` uses, `A` bookmark), `gearbox_veinminer`, `chunkmap`, `autopickup`.
  - **21 content-only Skyblock, endgame & building mods (`26.3`, verified on `26.4.1`):** `vastores`, `vastunify`, `vastdepths`, `vastcompressed`, `vaststar`, `silentgems`, `cratedelight`, `flesh_to_leather`, `netherstarrecipe`, `silk_spawners`, `salvage`, `simplylight`, `additional_lights`, `factory_blocks`, `xtonesreworked`, `mcwdoors`, `mcwfences`, `mcwpaths`, `mcwtrpdoors`, `betterfortresses`, `betterendisland`.
  - **10 client-only visual/QoL mods:** `appleskin_plus`, `ench_desc`, `item_scroller`, `particlerain`, `pickupnotifier_port`, `rarity_tooltips`, `realistic_drops`, `shulkerboxtooltip_hzn`, `smooth_swapping`, `zoom`.
- **256 quests across 8 chapters (`679 PP` total)** in `overrides/config/progression_book-quests.toml`, powered by **`progression_book 0.2.1`** (512-bit quest graph, scrollable chapter sidebar, pannable canvas, real 16×16 required item icon chips, `AllItems`/`AnyItem`/`CompletedQuests` goals, 12 Prestige perks across 2 pages, and multiplayer `/qteam` sync).
- **Custom synergistic LootBags tables** (`overrides/config/lootbags-tables.json` + `lootbags-server.toml`): boosted mob drops (`14%` hostile / `28%` strong / `100%` boss) and rewarding cross-mod loot across all 5 tiers — including `slime_ball`, `slime_block`, **`sky_gadgets:slime_boots`**, **`sky_gadgets:slime_sling`**, **`sky_gadgets:angel_ring`**, Ex Deorum, Mob Grinding Utils, Compact Machines, Chance Cubes, HNN, AE2, Energized Power, Apotheosis, Extended Crafting, MetaBees, and MetaSeeds.
- **Safe Chance Cubes default** (`overrides/config/chance_cubes-server.toml`): `enable_griefing = false` so an unlucky cube will not erase your starter void island.
- **Controller support:** Horizon (`26.4.1`) includes built-in native SDL controller/gamepad support (Xbox, DualSense, Switch Pro / Switch 2, Steam Controller) — no extra mod needed.

## Creating Your Skyblock World

1. Install **SkyForge: Horizon** from the Horizon Modpacks tab (or import `skyforge_horizon-0.1.0-alpha.hpack`).
2. Create a new world and select **World Type: `Skyblock (Void)`** (dedicated server: `level-type=skyblock_islands:skyblock`).
   - Do **not** pick vanilla Superflat, or you will hit grass/bedrock at `y=-60` instead of the void.
3. Run `/island create` once joined to generate your starter island and 13-item chest.
4. Right-click your **Progression Book** to open all **8 chapters / 256 quests** (or use `/qteam create <name>` for team-synced quests).

## Recommended Optional Shaders (not bundled in `.hpack`)

Install separately into `<instance>/shaderpacks/` and enable in **Options → Video Settings → Shaders → Shader Packs**:

- **`pixel_dusk` (`1.0.4`)** — pixel-art clouds, violet/gold sunsets, auroras, and mirror water.
- **`softlight` (`2.4.1`)** — lightweight high-FPS atmospheric lighting (6 sky schemes).
- **`rphoton` (`0.1.2-beta-en`)** — HDR port of Photon Shaders (best on dedicated GPUs).

## Mods Intentionally Excluded in `0.1.0-alpha`

- `inventory_hud_next` — optional add-on (omitted by default so its 3×9 overlay doesn't clutter the hotbar).
- `essence_crops` — pending upstream `26.4.1` SDK rebuild (`Backend::level_mod_forced_chunks`).
- `trinketlantern` — depends on `trinkets ^0.4` (`native-mod`, breaks pure-WASM zero-compile).
- `transmuta` — hit Horizon's 100 ms WASM epoch deadline during startup recipe-graph evaluation on large packs.

## Rebuilding

```sh
python3 tools/generate_quests.py   # Validates all 256 quests & item IDs, writes TOML
python3 tools/build_modpack.py     # Pins SHA-256s from index.json, builds dist/*.hpack
```

## License

MIT for modpack manifests, quest definitions, configs, and generator scripts. Each bundled mod retains its own license and author attribution in the Horizon registry.
