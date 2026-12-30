#!/usr/bin/env python3
"""Build horizon-modpack.toml and skyforge_horizon-1.0.0.hpack from index.json + local overrides."""

from __future__ import annotations

import hashlib
import json
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_TOML = ROOT / "horizon-modpack.toml"
OUT_HPACK = ROOT / "dist" / "skyforge_horizon-1.0.0.hpack"

# Curated mod list for SkyForge: Horizon (inspired by SkyFactory 4)
# Zero conflicts, zero horror mods, zero native mods (100% sandboxed WASM!).
PACK_MODS = [
    # --- First-party Skyblock Core (20 mods) ---
    "skyblock_islands",
    "forgiving_void",
    "twerking",
    "fast_leaf_decay",
    "sky_orchards",
    "botanypots_wasm",
    "exdeorum",
    "cobblegen",
    "snad",
    "simple_drawers",
    "trashcans",
    "mob_grinding_utils",
    "lootbags",
    "torchmaster_wasm",
    "elevator",
    "sky_gadgets",
    "progression_book",
    "compact_machines",
    "chance_cubes",
    "hostile_neural_networks",
    # --- Tech, Automation, Energy & Storage (26.4.1) ---
    "ae2_horizon",
    "metaae2",
    "energizedpower",
    "metapower",
    "extendedcrafting",
    "infinity_nexus_core",
    "infinity_nexus_cables",
    "infinity_nexus_miner",
    "metamachines",
    "metabees",
    "metaseeds",
    "metamobs",
    "transmuta",
    "iron_chests_next",
    "compact_blocks",
    # --- RPG, Gear, Villagers & Mobility (26.4.1) ---
    "apotheosis",
    "metaapotheosis",
    "metagear",
    "villagers_in_a_box",
    "grappling_hooks",
    "trinketlantern",
    "projectmach",
    "armored_elytra",
    # --- QoL, HUD & Visuals (26.4.1) ---
    "jei_horizon",
    "gearbox_waila",
    "gearbox_veinminer",
    "appleskin_plus",
    "shulkerboxtooltip_hzn",
    "chunkmap",
    "autopickup",
    "ench_desc",
    "inventory_hud_next",
    "dmyxs_mob_health_bars",
    "betterpingdisplay",
    "rarity_tooltips",
    "realistic_drops",
    "loot_beams_glow",
    "advancement_banners",
    "totemcounter",
    "zoom",
    "snaplook",
    "rustmotes",
    # --- Food & Structures (26.4.1) ---
    "ends_delight",
    "nethersdelight",
    "oceansdelight",
    "betterstrongholds",
    # --- Verified 26.3 WASM Extras (tested on 26.4.1 via blockseed_pack / Skyblock) ---
    "vastores",
    "vastunify",
    "vastdepths",
    "vastcompressed",
    "vaststar",
    "silentgems",
    "essence_crops",
    "agritechtwo",
    "cratedelight",
    "flesh_to_leather",
    "netherstarrecipe",
    "silk_spawners",
    "salvage",
    "clumps",
    "right_click_crops",
    "item_scroller",
    "smooth_swapping",
    "pickupnotifier_port",
    "particlerain",
    "simplylight",
    "additional_lights",
    "factory_blocks",
    "xtonesreworked",
    "mcwdoors",
    "mcwfences",
    "mcwpaths",
    "mcwtrpdoors",
    "betterfortresses",
    "betterendisland",
]

# Local SHA-256 overrides for mods waiting on registry merge/update.
LOCAL_OVERRIDES = {
    "progression_book": (
        "0.2.0",
        "fa2ffd8878b0e0dc9adf8abac8ed8a0f25c9b44241832677626c16f79029f006",
        "pending PR (0.2.0 dynamic 512-quest book)",
    ),
    "chance_cubes": (
        "0.1.0",
        "34e13e15cada417e5fc36467074281f25401e7fe2ffb744a0e0bb271ea9e7727",
        "open PR #4472",
    ),
    "hostile_neural_networks": (
        "0.1.0",
        "8f33c2bd90044c40bf7f71da91b4c25d7d26e11565ffc6cabf32943a9ea51d2a",
        "open PR #4473",
    ),
}


def main():
    idx = json.loads(
        urllib.request.urlopen(
            "https://horizon-rust.github.io/horizon-mods/index.json", timeout=20
        ).read()
    )
    projects = {p["id"]: p for p in idx.get("projects", [])}

    lines = [
        "format = 1",
        'id = "skyforge_horizon"',
        'name = "SkyForge: Horizon"',
        'version = "1.0.0"',
        'description = "A full 95-mod WebAssembly Skyblock modpack with 256 quests across 8 chapters, Sky Orchards, Ex Deorum, AE2, Energized Power, HNN, Compact Machines, Transmuta, Extended Crafting, and team-synced Prestige. Inspired by SkyFactory 4 by DarkPacks."',
        'authors = ["Simopich"]',
        'game = "26.4.1"',
        "",
    ]

    pending_notes = []
    seen = set()
    for mid in PACK_MODS:
        if mid in seen:
            continue
        seen.add(mid)
        if mid in LOCAL_OVERRIDES:
            ver, sha, note = LOCAL_OVERRIDES[mid]
            pending_notes.append(f"{mid} {ver} ({note})")
            lines.append(f"# NOTE: {note}")
        else:
            p = projects.get(mid)
            if not p:
                raise SystemExit(f"Mod missing from index.json: {mid}")
            v = p["versions"][0]
            ver = v["version"]
            sha = v["file"]["sha256"]
        lines.extend(
            [
                "[[mods]]",
                f'id = "{mid}"',
                f'version = "{ver}"',
                f'sha256 = "{sha}"',
                "on = true",
                "",
            ]
        )

    toml_text = "\n".join(lines)
    OUT_TOML.write_text(toml_text, encoding="utf-8")

    OUT_HPACK.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT_HPACK, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("horizon-modpack.toml", toml_text)
        overrides_dir = ROOT / "overrides"
        if overrides_dir.exists():
            for fp in sorted(overrides_dir.rglob("*")):
                if fp.is_file():
                    arc = str(fp.relative_to(ROOT)).replace("\\", "/")
                    z.write(fp, arc)

    hpack_sha = hashlib.sha256(OUT_HPACK.read_bytes()).hexdigest()
    print(f"OK! {len(seen)} mods pinned in {OUT_TOML.name}")
    print(f"Built {OUT_HPACK} ({OUT_HPACK.stat().st_size} bytes, sha256={hpack_sha})")
    if pending_notes:
        print("Pending registry entries before public .hpack PR:")
        for n in pending_notes:
            print("  -", n)


if __name__ == "__main__":
    main()
