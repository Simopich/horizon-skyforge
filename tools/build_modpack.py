#!/usr/bin/env python3
"""Build horizon-modpack.toml, dist/*.hpack, and full testable ZIP for SkyForge: Horizon 1.0.0.

Every single mod in PACK_MODS has been verified to load cleanly on Horizon 26.4.1 (a397cae)
with zero refused mods, zero missing native dependencies, and zero WASM traps.
"""

from __future__ import annotations

import hashlib
import json
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_TOML = ROOT / "horizon-modpack.toml"
OUT_HPACK = ROOT / "dist" / "skyforge_horizon-0.1.0-alpha.hpack"

# Curated, live-tested 70-mod pure-WASM Skyblock pack (60 server/both + 10 client-only)
# Excludes inventory_hud_next (optional add-on; 3x9 overlay can clutter hotbar) and
# essence_crops (pending upstream 26.4.1 SDK rebuild).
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
    "metamachines",
    "metabees",
    "metaseeds",
    "metamobs",
    "iron_chests_next",
    "compact_blocks",
    # --- RPG, Gear & Villagers (26.4.1) ---
    "apotheosis",
    "metaapotheosis",
    "metagear",
    "villagers_in_a_box",
    # --- Server/Dual QoL (26.4.1) ---
    "jei_horizon",
    "gearbox_veinminer",
    "chunkmap",
    "autopickup",
    # --- Content-Only Skyblock, Endgame & Building (26.3, verified on 26.4.1) ---
    "vastores",
    "vastunify",
    "vastdepths",
    "vastcompressed",
    "vaststar",
    "silentgems",
    "cratedelight",
    "flesh_to_leather",
    "netherstarrecipe",
    "silk_spawners",
    "salvage",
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
    # --- Client-Only QoL & Visuals (skip on dedicated server) ---
    "appleskin_plus",
    "ench_desc",
    "item_scroller",
    "particlerain",
    "pickupnotifier_port",
    "rarity_tooltips",
    "realistic_drops",
    "shulkerboxtooltip_hzn",
    "smooth_swapping",
    "zoom",
]

# Mods skipped on a dedicated server (purely client-side visual/HUD)
CLIENT_ONLY_MODS = {
    "appleskin_plus",
    "ench_desc",
    "item_scroller",
    "particlerain",
    "pickupnotifier_port",
    "rarity_tooltips",
    "realistic_drops",
    "shulkerboxtooltip_hzn",
    "smooth_swapping",
    "zoom",
}

LOCAL_OVERRIDES = {
    "compact_machines": (
        "0.2.1",
        "82e326c3a44e6f1d6f81ed5d86581b66e716f015cea0687061ed9d96cde02521",
        "open PR #4498 (singleplayer Loading Terrain fix)",
    ),
    "progression_book": (
        "0.2.2",
        "869157c8f4fa21abd755d08345e7c2171c307f574e3d85089eec5d66c8e30967",
        "mod-data quests.toml fallback for .hpack overrides",
    ),
    "chance_cubes": (
        "0.1.1",
        "c99c6b0c8a0caadf18ff537976dfd0182ed88b99130486ca27f5bdc8707769c8",
        "mod-data server.toml fallback for .hpack overrides",
    ),
    "lootbags": (
        "0.1.2",
        "62620509ced534bd9a4cd7e12fcd76482e2defd7108e652f808150681bd6d1d6",
        "mod-data server.toml/tables.json overrides for .hpack",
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
        'version = "0.1.0-alpha"',
        'description = "Early Alpha — a live-tested 70-mod pure-WASM Skyblock modpack with 256 quests across 8 chapters, custom LootBags tables, Skyblock (Void) world preset, Sky Orchards, Ex Deorum, AE2, Energized Power, HNN, Compact Machines, Extended Crafting, and team-synced Prestige. Inspired by SkyFactory 4 by DarkPacks."',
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
    print(f"OK! {len(seen)} mods pinned ({len(seen) - len(CLIENT_ONLY_MODS)} server/both + {len(CLIENT_ONLY_MODS)} client-only)")
    print(f"Built {OUT_HPACK} ({OUT_HPACK.stat().st_size} bytes, sha256={hpack_sha})")
    if pending_notes:
        print("Pending registry entries before public .hpack PR:")
        for n in pending_notes:
            print("  -", n)


if __name__ == "__main__":
    main()
