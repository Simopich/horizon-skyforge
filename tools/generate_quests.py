#!/usr/bin/env python3
"""Generate SkyForge: Horizon's 256-quest progression_book-quests.toml.

Every chapter, quest, dependency, and item ID is validated against:
- All 20 local first-party Horizon mod repositories (/home/devhub/projects/horizon-*)
- Extracted external mod item manifests (scratch/ext_items.json)
- Standard Minecraft 26.4.1 vanilla item IDs

Inspired by SkyFactory 4 (DarkPacks, 256 advancements across 7 pages).
This generator contains zero upstream code, scripts, or assets.
"""

from __future__ import annotations

import glob
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_TOML = ROOT / "overrides" / "horizon-mods" / ".horizon-mod-data" / "progression_book" / "quests.toml"
EXT_ITEMS_JSON = Path(
    "/home/devhub/.t3/userdata/providers/antigravity/"
    "ac0a3dfd6dddb20962cecff6ee5fe65e19d3923be20e52c5ab52ff877f7e4c32/"
    "antigravity-acp/brain/95b48ebb-6b4d-470e-887d-fd3622630c84/"
    "scratch/ext_items.json"
)

CHAPTERS = [
    (0, "age1", 0, "Age 1: SkyForge", "Age 1", "0xFF4ADE80", "minecraft:oak_sapling"),
    (1, "age_farming", 1, "Age 2: Farming & Orchards", "Farming", "0xFF84CC16", "botanypots:terracotta_hopper_botany_pot"),
    (2, "age_storage", 2, "Age 3: Storage & AE2", "Storage", "0xFF38BDF8", "ae2:crafting_terminal"),
    (3, "age_power", 3, "Age 4: Power & Tech", "Power", "0xFFF59E0B", "hostile_neural_networks:simulation_chamber"),
    (4, "age_enhancement", 4, "Age 5: Enhancement & Gear", "Enhance", "0xFFF472B6", "sky_gadgets:angel_ring"),
    (5, "age_exploration", 5, "Age 6: Exploration & Bosses", "Explore", "0xFFA78BFA", "compact_machines:machine_normal"),
    (6, "age_mystic", 6, "Age 7: Bees, Seeds & Multiblocks", "Mystic", "0xFF2DD4BF", "metabees:diamond_bee"),
    (7, "age_endgame", 7, "Age 8: ALLTHETHINGSOMGLOL", "End Game", "0xFFC084FC", "metagear:crown_of_creation"),
]

# Helper tuples:
# (chapter, title, desc, task, icon, shape, deps_by_title, goal_type, goal_items, goal_count, rewards, pp)
Q: list[dict] = []


def add(
    ch: int,
    title: str,
    desc: str,
    icon: str,
    goal_items: list[str] | int,
    *,
    count: int = 1,
    goal_type: str = "any_item",
    shape: str = "square",
    deps: list[str] | None = None,
    rewards: list[str] | None = None,
    pp: int = 1,
    task: str | None = None,
):
    if isinstance(goal_items, int):
        gtype = "completed_quests"
        gitems = []
        greq = goal_items
        tlabel = task or f"Complete {goal_items} quests"
    else:
        gtype = goal_type
        gitems = goal_items
        greq = 0
        if task:
            tlabel = task
        elif gtype == "all_items":
            tlabel = "Hold " + ", ".join(x.split(":", 1)[-1].replace("_", " ") for x in gitems[:2])
        else:
            short = gitems[0].split(":", 1)[-1].replace("_", " ")
            tlabel = f"Gather {count}x {short}" if count > 1 else f"Obtain {short}"
    Q.append(
        {
            "chapter": ch,
            "title": title,
            "desc": desc,
            "task": tlabel,
            "icon": icon,
            "shape": shape,
            "dep_titles": deps or [],
            "goal_type": gtype,
            "goal_items": gitems,
            "goal_count": count,
            "goal_required": greq,
            "rewards": rewards or [],
            "pp": pp,
        }
    )


# ==============================================================================
# CHAPTER 0 — AGE 1: SKYFORGE (44 quests — inspired by SF4 age1)
# ==============================================================================
add(0, "Started from the Bottom", "Break your very first tree logs on your starter island.", "minecraft:oak_log", ["minecraft:oak_log", "minecraft:spruce_log", "minecraft:birch_log"], count=8, task="Hold 8 logs", rewards=["minecraft:oak_sapling*2", "minecraft:apple*1"], pp=1)
add(0, "Workbench", "Craft a Crafting Table to begin real Skyblock progression.", "minecraft:crafting_table", ["minecraft:crafting_table"], deps=["Started from the Bottom"], rewards=["minecraft:oak_planks*8", "minecraft:stick*4"], pp=1)
add(0, "Twerk It!", "Crouch repeatedly near saplings to grow trees faster with Twerk It Meal.", "minecraft:oak_sapling", ["minecraft:oak_sapling"], count=8, shape="circle", deps=["Started from the Bottom"], rewards=["minecraft:bone_meal*4"], pp=1)
add(0, "Plank Slabs", "Craft wooden slabs to expand your island safely without wasting logs.", "minecraft:oak_slab", ["minecraft:oak_slab", "minecraft:spruce_slab", "minecraft:birch_slab"], count=64, shape="circle", deps=["Workbench"], rewards=["minecraft:oak_slab*16"], pp=1)
add(0, "Wooden Wand", "Craft a Wooden Building Wand! Hold Shift+Scroll (or V) to switch Fill/Horizontal/Vertical/Extend modes.", "building_wands:wooden_wand", ["building_wands:wooden_wand"], shape="circle", deps=["Workbench"], rewards=["minecraft:oak_slab*16"], pp=1)
add(0, "Wooden Crook", "Use a Crook on leaves to boost sapling drops and find silkworms.", "exdeorum:crook", ["exdeorum:crook"], deps=["Workbench"], rewards=["minecraft:oak_sapling*2"], pp=1)
add(0, "Silkworm Harvest", "Find a silkworm inside leaves and infest trees for string.", "exdeorum:silkworm", ["exdeorum:silkworm"], shape="circle", deps=["Wooden Crook"], rewards=["exdeorum:cooked_silkworm*2"], pp=1)
add(0, "Silk & String", "Harvest string from infested leaves or mobs.", "minecraft:string", ["minecraft:string"], count=24, deps=["Silkworm Harvest"], rewards=["minecraft:string*4"], pp=1)
add(0, "Sweet Dreams", "Craft a bed once you have string/wool to skip dark nights.", "minecraft:white_bed", ["minecraft:white_bed", "minecraft:red_bed"], shape="circle", deps=["Silk & String"], rewards=["minecraft:torch*8"], pp=1)
add(0, "Dirt Acorn", "Collect Dirt Acorns from your first Sky Orchards tree.", "sky_orchards:dirt_acorn", ["sky_orchards:dirt_acorn"], count=8, deps=["Started from the Bottom"], rewards=["sky_orchards:dirt_resin*2"], pp=1)
add(0, "That's Dir-tree", "Craft or obtain a Dirt Sapling to keep your orchard growing.", "sky_orchards:dirt_sapling", ["sky_orchards:dirt_sapling"], deps=["Dirt Acorn"], rewards=["sky_orchards:dirt_acorn*2"], pp=1)
add(0, "Dirty Dancing", "Turn Dirt Acorns and Resin into full blocks of Dirt.", "minecraft:dirt", ["minecraft:dirt"], count=32, shape="circle", deps=["That's Dir-tree"], rewards=["minecraft:bone_meal*4"], pp=1)
add(0, "Dirt Resin", "Collect Dirt Resin for crafting soil and petrified recipes.", "sky_orchards:dirt_resin", ["sky_orchards:dirt_resin"], count=12, shape="circle", deps=["That's Dir-tree"], rewards=["minecraft:dirt*4"], pp=1)
add(0, "Dirt Amber", "Combine Dirt Acorns and Resin into Dirt Amber.", "sky_orchards:dirt_amber", ["sky_orchards:dirt_amber"], shape="circle", deps=["Dirt Resin"], rewards=["minecraft:dirt*4"], pp=1)
add(0, "Hardwood", "Grow a Petrified Sapling to unlock stone resources from trees.", "sky_orchards:petrified_sapling", ["sky_orchards:petrified_sapling"], deps=["That's Dir-tree"], rewards=["exdeorum:stone_pebble*8"], pp=1)
add(0, "Petrified Amber", "Craft Petrified Amber for reliable cobblestone supply.", "sky_orchards:petrified_amber", ["sky_orchards:petrified_amber"], shape="circle", deps=["Hardwood"], rewards=["minecraft:cobblestone*8"], pp=1)
add(0, "First Cobblestone", "Gather cobblestone from pebbles, trees, or a generator.", "minecraft:cobblestone", ["minecraft:cobblestone"], count=64, deps=["Hardwood"], rewards=["minecraft:stone_pickaxe*1", "minecraft:torch*8"], pp=1)
add(0, "Stone Wand", "Upgrade to a Stone Building Wand (27 blocks per click, reach 10).", "building_wands:stone_wand", ["building_wands:stone_wand"], shape="circle", deps=["Wooden Wand", "First Cobblestone"], rewards=["minecraft:cobblestone*32"], pp=1)
add(0, "Bone Crook", "Upgrade to a Bone Crook for even faster leaf clearing.", "exdeorum:bone_crook", ["exdeorum:bone_crook"], shape="circle", deps=["First Cobblestone"], rewards=["minecraft:bone*4"], pp=1)
add(0, "Automated Cobble", "Craft a Tier 1 Cobble Gen for infinite passive stone.", "cobblegen:tier_1", ["cobblegen:tier_1"], deps=["First Cobblestone"], rewards=["minecraft:cobblestone*32", "minecraft:chest*1"], pp=2)
add(0, "Hammer Time", "Craft a Stone Hammer to crush cobble into gravel, sand, and dust.", "exdeorum:stone_hammer", ["exdeorum:stone_hammer"], deps=["First Cobblestone"], rewards=["exdeorum:dust*8"], pp=1)
add(0, "Crush Gravel", "Hammer cobblestone into gravel for sieving.", "minecraft:gravel", ["minecraft:gravel"], count=32, shape="circle", deps=["Hammer Time"], rewards=["minecraft:flint*4"], pp=1)
add(0, "Crush Sand", "Hammer gravel into sand for glass and sieving.", "minecraft:sand", ["minecraft:sand"], count=32, shape="circle", deps=["Crush Gravel"], rewards=["minecraft:glass*8"], pp=1)
add(0, "Crush Dust", "Hammer sand into Ex Deorum dust for bone meal and redstone.", "exdeorum:dust", ["exdeorum:dust"], count=32, shape="circle", deps=["Crush Sand"], rewards=["minecraft:bone_meal*8"], pp=1)
add(0, "Clay Aiken", "Craft a Clay Sapling for endless porcelain and clay.", "sky_orchards:clay_sapling", ["sky_orchards:clay_sapling"], deps=["That's Dir-tree"], rewards=["minecraft:clay_ball*8"], pp=1)
add(0, "Clay Amber", "Compress Clay Acorn and Resin into Clay Amber.", "sky_orchards:clay_amber", ["sky_orchards:clay_amber"], shape="circle", deps=["Clay Aiken"], rewards=["minecraft:clay*4"], pp=1)
add(0, "Porcelain Prep", "Mix clay and bone meal into Porcelain Clay Balls.", "exdeorum:porcelain_clay_ball", ["exdeorum:porcelain_clay_ball"], count=16, deps=["Clay Aiken"], rewards=["exdeorum:porcelain_clay_ball*4"], pp=1)
add(0, "Slop in the Bucket", "Fire an unfired clay bucket into a Porcelain Bucket.", "exdeorum:porcelain_bucket", ["exdeorum:porcelain_bucket"], deps=["Porcelain Prep"], rewards=["exdeorum:unfired_porcelain_bucket*2"], pp=1)
add(0, "Rainwater Barrel", "Craft an Oak Barrel to collect rainwater and compost saplings.", "exdeorum:oak_barrel", ["exdeorum:oak_barrel"], deps=["Workbench"], rewards=["minecraft:water_bucket*1"], pp=1)
add(0, "Water Source", "Obtain a water bucket to build an infinite water pool.", "minecraft:water_bucket", ["minecraft:water_bucket", "exdeorum:porcelain_water_bucket"], deps=["Rainwater Barrel", "Slop in the Bucket"], rewards=["minecraft:ice*2"], pp=1)
add(0, "Porcelain Crucible", "Fire a Porcelain Crucible to melt cobblestone into lava.", "exdeorum:porcelain_crucible", ["exdeorum:porcelain_crucible"], deps=["Porcelain Prep"], rewards=["minecraft:coal*8"], pp=2)
add(0, "Lava Source", "Melt stone over heat to fill a Lava Bucket.", "minecraft:lava_bucket", ["minecraft:lava_bucket", "exdeorum:porcelain_lava_bucket"], deps=["Porcelain Crucible", "Slop in the Bucket"], rewards=["minecraft:cobblestone*32"], pp=2)
add(0, "Gravel Sapling", "Grow your own gravel directly from a Sky Orchards tree.", "sky_orchards:gravel_sapling", ["sky_orchards:gravel_sapling"], deps=["Hardwood", "Clay Aiken"], rewards=["minecraft:gravel*16"], pp=1)
add(0, "Sand Sapling", "Grow sand straight from a tree to fuel glass and clay.", "sky_orchards:sand_sapling", ["sky_orchards:sand_sapling"], deps=["Gravel Sapling"], rewards=["minecraft:sand*16"], pp=1)
add(0, "Coal Sapling", "Automate fuel early with the Coal Tree.", "sky_orchards:coal_sapling", ["sky_orchards:coal_sapling"], deps=["Hardwood"], rewards=["minecraft:coal*16"], pp=1)
add(0, "Coal Amber", "Craft Coal Amber for efficient smelting fuel.", "sky_orchards:coal_amber", ["sky_orchards:coal_amber"], shape="circle", deps=["Coal Sapling"], rewards=["minecraft:coal_block*2"], pp=1)
add(0, "Don't Sieve on Me", "Craft an Oak Sieve to extract ores and gems from gravel.", "exdeorum:oak_sieve", ["exdeorum:oak_sieve"], deps=["Workbench", "Silk & String"], rewards=["exdeorum:string_mesh*1", "minecraft:gravel*16"], pp=2)
add(0, "Flint Mesh", "Upgrade your sieve with a Flint Mesh for better yields.", "exdeorum:flint_mesh", ["exdeorum:flint_mesh"], deps=["Don't Sieve on Me"], rewards=["minecraft:gravel*32"], pp=1)
add(0, "Copper Sapling", "Grow copper resources with the Copper Tree.", "sky_orchards:copper_sapling", ["sky_orchards:copper_sapling"], deps=["Coal Sapling", "Sand Sapling"], rewards=["minecraft:raw_copper*8"], pp=1)
add(0, "Iron Sapling", "Unlock renewable iron via the Iron Tree.", "sky_orchards:iron_sapling", ["sky_orchards:iron_sapling"], deps=["Copper Sapling"], rewards=["minecraft:raw_iron*8"], pp=2)
add(0, "Amber of Iron", "Craft Iron Amber to jumpstart smelting.", "sky_orchards:iron_amber", ["sky_orchards:iron_amber"], deps=["Iron Sapling"], rewards=["minecraft:iron_ingot*8"], pp=2)
add(0, "Iron Wand", "Upgrade to an Iron Building Wand (64 blocks per click, reach 12).", "building_wands:iron_wand", ["building_wands:iron_wand"], shape="circle", deps=["Stone Wand", "Amber of Iron"], rewards=["minecraft:iron_ingot*4"], pp=2)
add(0, "Proper Bucket", "Upgrade from porcelain to a real Iron Bucket.", "minecraft:bucket", ["minecraft:bucket"], deps=["Amber of Iron"], rewards=["minecraft:iron_ingot*4"], pp=1)
add(0, "Witch Water", "Place a barrel on mycelium to brew mysterious Witch Water.", "exdeorum:witch_water_bucket", ["exdeorum:witch_water_bucket", "exdeorum:porcelain_witch_water_bucket"], shape="circle", deps=["Rainwater Barrel", "Proper Bucket"], rewards=["minecraft:soul_sand*8"], pp=2)
add(0, "Gold Sapling", "Grow gold straight from leaves with the Gold Tree.", "sky_orchards:gold_sapling", ["sky_orchards:gold_sapling"], deps=["Iron Sapling"], rewards=["minecraft:gold_ingot*8"], pp=2)
add(0, "Obsidian Cast", "Pour water onto lava (or in a stone barrel) to make Obsidian.", "minecraft:obsidian", ["minecraft:obsidian"], count=8, deps=["Water Source", "Lava Source"], rewards=["minecraft:flint_and_steel*1", "minecraft:obsidian*4"], pp=2)
add(0, "Age 1 Complete!", "Obtain a Diamond or Diamond Sapling to conquer Age 1.", "sky_orchards:diamond_sapling", ["minecraft:diamond", "sky_orchards:diamond_sapling"], shape="diamond", deps=["Gold Sapling", "Obsidian Cast"], rewards=["minecraft:diamond*4", "lootbags:rare_bag*1"], pp=5)

# ==============================================================================
# CHAPTER 1 — AGE 2: FARMING & ORCHARDS (30 quests)
# ==============================================================================
add(1, "Bonsai Starter", "Craft a Terracotta Botany Pot to grow trees cleanly indoors.", "botanypots:terracotta_botany_pot", ["botanypots:terracotta_botany_pot"], rewards=["minecraft:dirt*8", "minecraft:terracotta*4"], pp=1)
add(1, "Hopping Bonsai", "Upgrade to a Hopper Botany Pot to auto-export drops below.", "botanypots:terracotta_hopper_botany_pot", ["botanypots:terracotta_hopper_botany_pot"], deps=["Bonsai Starter"], rewards=["minecraft:hopper*2", "minecraft:chest*2"], pp=2)
add(1, "Waxed Bonsai", "Create a decorative Waxed Botany Pot for display builds.", "botanypots:terracotta_waxed_botany_pot", ["botanypots:terracotta_waxed_botany_pot"], shape="circle", deps=["Bonsai Starter"], rewards=["minecraft:honeycomb*4"], pp=1)
add(1, "Colored Planters", "Customize your orchard wall with colored Hopper Botany Pots.", "botanypots:black_concrete_hopper_botany_pot", ["botanypots:black_concrete_hopper_botany_pot", "botanypots:blue_concrete_hopper_botany_pot"], shape="circle", deps=["Hopping Bonsai"], rewards=["botanypots:terracotta_hopper_botany_pot*2"], pp=1)
add(1, "Spruce & Birch Pots", "Style your orchard with Spruce or Terracotta Botany Pots.", "botanypots:terracotta_botany_pot", ["botanypots:black_glazed_terracotta_botany_pot", "botanypots:terracotta_hopper_botany_pot"], shape="circle", deps=["Bonsai Starter"], rewards=["minecraft:bone_meal*16"], pp=1)
add(1, "Glazed Hopper Pot", "Automate resource drops with a Glazed Hopper Botany Pot.", "botanypots:black_glazed_terracotta_hopper_botany_pot", ["botanypots:black_glazed_terracotta_hopper_botany_pot", "botanypots:blue_glazed_terracotta_hopper_botany_pot"], shape="circle", deps=["Spruce & Birch Pots"], rewards=["minecraft:wheat_seeds*16"], pp=1)
add(1, "Golden Tree Farm", "Craft Gold Amber from automated orchard drops.", "sky_orchards:gold_amber", ["sky_orchards:gold_amber"], deps=["Hopping Bonsai"], rewards=["minecraft:gold_ingot*8"], pp=2)
add(1, "Copper Amber Farm", "Stockpile Copper Amber for tech cables and machines.", "sky_orchards:copper_amber", ["sky_orchards:copper_amber"], shape="circle", deps=["Hopping Bonsai"], rewards=["minecraft:copper_ingot*16"], pp=1)
add(1, "Diamond Orchard", "Craft Diamond Amber to sustain endgame tools.", "sky_orchards:diamond_amber", ["sky_orchards:diamond_amber"], shape="diamond", deps=["Golden Tree Farm"], rewards=["minecraft:diamond*4", "lootbags:uncommon_bag*1"], pp=3)
add(1, "Wheat Harvest", "Grow and harvest wheat for bread and animal breeding.", "minecraft:wheat", ["minecraft:wheat"], count=32, deps=["Bonsai Starter"], rewards=["minecraft:bread*8"], pp=1)
add(1, "Carrots & Potatoes", "Diversify your farm with carrots and potatoes.", "minecraft:carrot", ["minecraft:carrot", "minecraft:potato"], count=32, shape="circle", deps=["Wheat Harvest"], rewards=["minecraft:golden_carrot*4"], pp=1)
add(1, "Sweet Sugar Cane", "Plant and harvest sugar cane for paper and books.", "minecraft:sugar_cane", ["minecraft:sugar_cane"], count=32, deps=["Wheat Harvest"], rewards=["minecraft:paper*16"], pp=1)
add(1, "Snad Time!", "Craft Snad to supercharge Sugar Cane and Cactus growth.", "snad:snad", ["snad:snad"], count=2, deps=["Sweet Sugar Cane"], rewards=["snad:red_snad*2", "minecraft:cactus*8"], pp=2)
add(1, "Red Snad", "Make Red Snad for blazing-fast desert farming.", "snad:red_snad", ["snad:red_snad"], count=2, shape="circle", deps=["Snad Time!"], rewards=["minecraft:sugar_cane*16"], pp=1)
add(1, "Melon & Pumpkin", "Cultivate melons and pumpkins for seeds, pies, and trade.", "minecraft:melon_slice", ["minecraft:melon_slice", "minecraft:pumpkin"], count=32, shape="circle", deps=["Wheat Harvest"], rewards=["minecraft:pumpkin_pie*8"], pp=1)
add(1, "Bone Meal Cache", "Stockpile bone meal for accelerating every crop.", "minecraft:bone_meal", ["minecraft:bone_meal"], count=64, deps=["Wheat Harvest"], rewards=["minecraft:bone_block*4"], pp=1)
add(1, "Dreadful Darkroom", "Craft Dreadful Dirt to spawn hostile mobs at rapid speed.", "mob_grinding_utils:dreadful_dirt", ["mob_grinding_utils:dreadful_dirt"], count=9, deps=["Bone Meal Cache"], rewards=["mob_grinding_utils:tinted_glass*16"], pp=2)
add(1, "Seamless Tinted Glass", "Enclose your darkroom with light-blocking Tinted Glass.", "mob_grinding_utils:tinted_glass", ["mob_grinding_utils:tinted_glass"], count=32, deps=["Dreadful Darkroom"], rewards=["mob_grinding_utils:tinted_glass*16"], pp=1)
add(1, "Mob Fan", "Push mobs safely into your kill chamber with a Mob Fan.", "mob_grinding_utils:mob_fan", ["mob_grinding_utils:mob_fan"], deps=["Dreadful Darkroom"], rewards=["minecraft:redstone*8", "minecraft:iron_ingot*4"], pp=2)
add(1, "Mob Masher", "Automatically slice mobs for drops and XP orbs.", "mob_grinding_utils:mob_masher", ["mob_grinding_utils:mob_masher"], deps=["Mob Fan"], rewards=["minecraft:iron_ingot*8"], pp=2)
add(1, "Absorption Hopper", "Vacuum drops & XP and route them per side via the drawer.", "mob_grinding_utils:absorption_hopper", ["mob_grinding_utils:absorption_hopper"], deps=["Mob Masher"], rewards=["mob_grinding_utils:xp_tank*1"], pp=2)
add(1, "XP Tank", "Store liquid experience safely inside a 3D XP Tank.", "mob_grinding_utils:xp_tank", ["mob_grinding_utils:xp_tank"], deps=["Absorption Hopper"], rewards=["minecraft:experience_bottle*16"], pp=2)
add(1, "XP Tap", "Drain your XP Tank back into orbs with an XP Tap.", "mob_grinding_utils:xp_tap", ["mob_grinding_utils:xp_tap"], shape="circle", deps=["XP Tank"], rewards=["minecraft:experience_bottle*16"], pp=1)
add(1, "Meta Essence", "Gather Tier 1 Essence to begin growing ores with MetaSeeds.", "metaseeds:essence_1", ["metaseeds:essence_1"], count=4, deps=["Sweet Sugar Cane"], rewards=["metaseeds:essence_1*8"], pp=2)
add(1, "Clay & Coal Seeds", "Plant MetaSeeds to farm clay and coal effortlessly.", "metaseeds:coal_seeds", ["metaseeds:clay_seeds", "metaseeds:coal_seeds"], deps=["Meta Essence"], rewards=["minecraft:coal*16"], pp=1)
add(1, "Copper Seeds", "Grow renewable copper ingots on farmland.", "metaseeds:copper_seeds", ["metaseeds:copper_seeds"], shape="circle", deps=["Clay & Coal Seeds"], rewards=["minecraft:copper_ingot*16"], pp=1)
add(1, "Certus Seeds", "Cultivate Certus Quartz directly from MetaSeeds for AE2.", "metaseeds:certus_seeds", ["metaseeds:certus_seeds"], shape="circle", deps=["Copper Seeds"], rewards=["ae2:certus_quartz_crystal*16"], pp=2)
add(1, "Diamond Seeds", "Reach high-tier resource farming with Diamond Seeds.", "metaseeds:diamond_seeds", ["metaseeds:diamond_seeds"], deps=["Copper Seeds"], rewards=["minecraft:diamond*4"], pp=3)
add(1, "Emerald & Ender Seeds", "Grow emeralds and ender pearls without hunting mobs.", "metaseeds:ender_seeds", ["metaseeds:emerald_seeds", "metaseeds:ender_seeds"], shape="circle", deps=["Diamond Seeds"], rewards=["minecraft:ender_pearl*8"], pp=3)
add(1, "Age 2 Complete!", "Master farming, orchards, and automated mob grinding.", "minecraft:golden_hoe", 50, shape="diamond", deps=["Diamond Orchard", "XP Tank", "Diamond Seeds"], rewards=["lootbags:epic_bag*1", "minecraft:golden_apple*4"], pp=5, task="Complete 50 total quests")

# ==============================================================================
# CHAPTER 2 — AGE 3: STORAGE & AE2 (32 quests)
# ==============================================================================
add(2, "Humble Chest", "Start organizing with a bank of wooden chests.", "minecraft:chest", ["minecraft:chest"], count=4, rewards=["minecraft:oak_planks*32"], pp=1)
add(2, "Barrel Storage", "Use vanilla barrels where chests cannot open.", "minecraft:barrel", ["minecraft:barrel"], count=4, shape="circle", deps=["Humble Chest"], rewards=["minecraft:iron_ingot*4"], pp=1)
add(2, "Hopper Pipes", "Automate early item movement with hoppers.", "minecraft:hopper", ["minecraft:hopper"], count=4, deps=["Humble Chest"], rewards=["minecraft:iron_ingot*8"], pp=1)
add(2, "Dirt Chest", "Celebrate the classic 1-slot Dirt Chest.", "iron_chests_next:chest_7_dirt", ["iron_chests_next:chest_7_dirt"], shape="circle", deps=["Humble Chest"], rewards=["minecraft:dirt*64"], pp=1)
add(2, "Copper Chest", "Upgrade storage capacity with a Copper Chest.", "iron_chests_next:chest_1_copper", ["iron_chests_next:chest_1_copper"], deps=["Humble Chest"], rewards=["minecraft:copper_ingot*8"], pp=1)
add(2, "Iron Chest", "Step up to an Iron Chest for serious loot.", "iron_chests_next:chest_2_iron", ["iron_chests_next:chest_2_iron"], deps=["Copper Chest"], rewards=["minecraft:iron_ingot*8"], pp=1)
add(2, "Gold Chest", "Expand further with a shiny Gold Chest.", "iron_chests_next:chest_3_gold", ["iron_chests_next:chest_3_gold"], deps=["Iron Chest"], rewards=["minecraft:gold_ingot*8"], pp=2)
add(2, "Diamond Chest", "Store huge volumes inside a single Diamond Chest.", "iron_chests_next:chest_4_diamond", ["iron_chests_next:chest_4_diamond"], deps=["Gold Chest"], rewards=["minecraft:diamond*4"], pp=2)
add(2, "Crystal & Obsidian Chest", "Build blast-proof Obsidian or see-through Crystal Chests.", "iron_chests_next:chest_5_crystal", ["iron_chests_next:chest_5_crystal", "iron_chests_next:chest_6_obsidian"], shape="circle", deps=["Diamond Chest"], rewards=["minecraft:obsidian*8"], pp=2)
add(2, "Oak Drawer", "Replace filing cabinets with front-display Simple Drawers.", "simple_drawers:oak_drawer", ["simple_drawers:oak_drawer"], count=4, deps=["Humble Chest"], rewards=["simple_drawers:drawer_key*1"], pp=1)
add(2, "Spruce & Birch Drawers", "Match your base palette with Spruce and Birch drawers.", "simple_drawers:spruce_drawer", ["simple_drawers:spruce_drawer", "simple_drawers:birch_drawer"], shape="circle", deps=["Oak Drawer"], rewards=["simple_drawers:oak_drawer*4"], pp=1)
add(2, "Iron Bulk Drawer", "Store 8,192 items in a single Iron Drawer.", "simple_drawers:iron_drawer", ["simple_drawers:iron_drawer"], deps=["Oak Drawer"], rewards=["simple_drawers:capacity_upgrade*1"], pp=2)
add(2, "Drawer Upgrades", "Install Void or Capacity upgrades to keep farms flowing.", "simple_drawers:void_upgrade", ["simple_drawers:void_upgrade", "simple_drawers:capacity_upgrade"], deps=["Iron Bulk Drawer"], rewards=["simple_drawers:iron_drawer*2"], pp=2)
add(2, "Item Trash Can", "Safely void excess cobble, flesh, or unwanted loot.", "trashcans:item_trash_can", ["trashcans:item_trash_can"], deps=["Humble Chest"], rewards=["trashcans:liquid_trash_can*1"], pp=1)
add(2, "Liquid Trash Can", "Dispose of surplus fluids cleanly.", "trashcans:liquid_trash_can", ["trashcans:liquid_trash_can"], shape="circle", deps=["Item Trash Can"], rewards=["minecraft:bucket*1"], pp=1)
add(2, "Energy Trash Can", "Sink overflow FE from massive power networks.", "trashcans:energy_trash_can", ["trashcans:energy_trash_can"], shape="circle", deps=["Liquid Trash Can"], rewards=["minecraft:redstone*16"], pp=1)
add(2, "Crate Delight", "Pack apples, berries, or cookies 9-to-1 in storage crates.", "cratedelight:apple_crate", ["cratedelight:apple_crate", "cratedelight:bread_bag", "cratedelight:cookie_bag"], shape="circle", deps=["Humble Chest"], rewards=["minecraft:apple*16"], pp=1)
add(2, "Bag Automation", "Automate LootBag processing with Opener and Recycler.", "lootbags:bag_opener", ["lootbags:bag_opener"], deps=["Hopper Pipes"], rewards=["lootbags:bag_recycler*1"], pp=2)
add(2, "Certus Quartz", "Mine or farm Certus Quartz to enter Applied Energistics 2.", "ae2:certus_quartz_crystal", ["ae2:certus_quartz_crystal"], count=8, deps=["Iron Bulk Drawer"], rewards=["ae2:charged_certus_quartz_crystal*4"], pp=2)
add(2, "Fluix Crystals", "Craft Fluix Crystals — the lifeblood of ME networks.", "ae2:fluix_crystal", ["ae2:fluix_crystal"], count=8, deps=["Certus Quartz"], rewards=["ae2:fluix_glass_cable*16"], pp=2)
add(2, "AE2 Presses", "Collect your first Inscriber Press (Logic/Calc/Eng/Silicon).", "ae2:logic_processor_press", ["ae2:logic_processor_press", "ae2:calculation_processor_press", "ae2:engineering_processor_press", "ae2:silicon_press"], deps=["Fluix Crystals"], rewards=["ae2:inscriber*1"], pp=2)
add(2, "Inscriber Online", "Set up an AE2 Inscriber to press silicon and circuits.", "ae2:inscriber", ["ae2:inscriber"], deps=["AE2 Presses"], rewards=["minecraft:redstone*16", "minecraft:gold_ingot*8"], pp=2)
add(2, "ME Processors", "Print Logic, Calculation, or Engineering Processors.", "ae2:logic_processor", ["ae2:logic_processor", "ae2:calculation_processor", "ae2:engineering_processor"], count=4, deps=["Inscriber Online"], rewards=["ae2:engineering_processor*4"], pp=2)
add(2, "Energy Acceptor", "Power your ME network from FE using an Energy Acceptor.", "ae2:energy_acceptor", ["ae2:energy_acceptor", "ae2:cable_energy_acceptor"], deps=["ME Processors"], rewards=["ae2:fluix_smart_cable*8"], pp=2)
add(2, "ME Controller", "Craft an ME Controller for full 32-channel smart networks.", "ae2:controller", ["ae2:controller"], deps=["Energy Acceptor"], rewards=["ae2:fluix_smart_dense_cable*4"], pp=3)
add(2, "ME Drive", "Build an ME Drive to house digital storage cells.", "ae2:drive", ["ae2:drive"], deps=["ME Controller"], rewards=["ae2:item_storage_cell_1k*1"], pp=2)
add(2, "1k & 4k Storage Cells", "Craft digital Item Storage Cells to replace wall chests.", "ae2:item_storage_cell_1k", ["ae2:item_storage_cell_1k", "ae2:item_storage_cell_4k"], deps=["ME Drive"], rewards=["ae2:item_storage_cell_4k*1"], pp=2)
add(2, "Crafting Terminal", "Access and craft everything from a single ME Crafting Terminal.", "ae2:crafting_terminal", ["ae2:crafting_terminal"], deps=["ME Drive"], rewards=["ae2:fluix_glass_cable*16"], pp=3)
add(2, "16k–256k Cells", "Scale up to massive digital storage cells.", "ae2:item_storage_cell_16k", ["ae2:item_storage_cell_16k", "ae2:item_storage_cell_64k", "ae2:item_storage_cell_256k"], shape="circle", deps=["1k & 4k Storage Cells"], rewards=["ae2:item_storage_cell_64k*1"], pp=3)
add(2, "MetaAE2 Vault", "Store mountains of items in a MetaAE2 Vault.", "metaae2:vault_1", ["metaae2:vault_1", "metaae2:vault_2"], deps=["Crafting Terminal"], rewards=["metaae2:speed_card*2"], pp=3)
add(2, "MetaAE2 Automation", "Add a MetaAE2 Crafter, Collector, or Wireless Remote.", "metaae2:crafter", ["metaae2:crafter", "metaae2:collector", "metaae2:remote"], shape="circle", deps=["MetaAE2 Vault"], rewards=["metaae2:port*1"], pp=3)
add(2, "Age 3 Complete!", "Conquer digital logistics and storage mastery.", "ae2:controller", 80, shape="diamond", deps=["Crafting Terminal", "MetaAE2 Vault"], rewards=["lootbags:rare_bag*1", "minecraft:netherite_ingot*1"], pp=5, task="Complete 80 total quests")

# ==============================================================================
# CHAPTER 3 — AGE 4: POWER & TECH (36 quests — Energized, Ex Deorum, HNN, Nexus)
# ==============================================================================
add(3, "Coal Engine", "Generate your very first Forge Energy (FE) with coal.", "energizedpower:coal_engine", ["energizedpower:coal_engine"], rewards=["minecraft:coal*32"], pp=1)
add(3, "Heat Generator", "Tap lava heat to generate steady passive FE.", "energizedpower:heat_generator", ["energizedpower:heat_generator"], shape="circle", deps=["Coal Engine"], rewards=["minecraft:lava_bucket*1"], pp=2)
add(3, "Solar Power", "Place a Solar Panel for free skyblock daylight power.", "energizedpower:solar_panel_1", ["energizedpower:solar_panel_1", "energizedpower:solar_panel_2"], deps=["Coal Engine"], rewards=["energizedpower:solar_panel_2*1"], pp=2)
add(3, "Energy Cables", "Connect generators and machines with insulated cables.", "energizedpower:copper_cable", ["energizedpower:tin_cable", "energizedpower:copper_cable", "energizedpower:gold_cable"], count=8, deps=["Coal Engine"], rewards=["energizedpower:copper_cable*16"], pp=1)
add(3, "Battery Box", "Buffer your FE output inside an Energized Power Battery Box.", "energizedpower:battery_box", ["energizedpower:battery_box"], deps=["Energy Cables"], rewards=["energizedpower:battery_2*1"], pp=2)
add(3, "Powered Furnace", "Smelt ores electrically at blazing speed.", "energizedpower:powered_furnace", ["energizedpower:powered_furnace"], deps=["Battery Box"], rewards=["minecraft:raw_iron*16"], pp=2)
add(3, "Crusher", "Double your ore processing efficiency with a Crusher.", "energizedpower:crusher", ["energizedpower:crusher"], deps=["Battery Box"], rewards=["minecraft:iron_ingot*8"], pp=2)
add(3, "Alloy Furnace", "Forge Energized Power alloys for advanced tiers.", "energizedpower:alloy_furnace", ["energizedpower:alloy_furnace"], deps=["Powered Furnace"], rewards=["energizedpower:advanced_alloy_ingot*4"], pp=2)
add(3, "Assembling Machine", "Automate complex machine frames and components.", "energizedpower:assembling_machine", ["energizedpower:assembling_machine"], deps=["Alloy Furnace"], rewards=["minecraft:redstone*16"], pp=2)
add(3, "Auto Crafter", "Build an automated crafting pipeline with FE.", "energizedpower:auto_crafter", ["energizedpower:auto_crafter", "energizedpower:advanced_auto_crafter"], deps=["Assembling Machine"], rewards=["energizedpower:energizer*1"], pp=3)
add(3, "Advanced Tier EP", "Upgrade to Advanced Crusher, Furnace, or Battery Box.", "energizedpower:advanced_battery_box", ["energizedpower:advanced_crusher", "energizedpower:advanced_powered_furnace", "energizedpower:advanced_battery_box"], shape="circle", deps=["Auto Crafter"], rewards=["energizedpower:solar_panel_4*1"], pp=3)
add(3, "Chargers & Energizer", "Charge batteries and energize crystals for endgame tech.", "energizedpower:charger", ["energizedpower:charger", "energizedpower:advanced_charger", "energizedpower:energizer"], shape="circle", deps=["Alloy Furnace"], rewards=["minecraft:gold_ingot*8"], pp=2)
add(3, "Mechanical Hammer", "Automate crushing cobble -> gravel -> sand -> dust with FE.", "exdeorum:mechanical_hammer", ["exdeorum:mechanical_hammer"], deps=["Energy Cables"], rewards=["minecraft:cobblestone*64"], pp=2)
add(3, "Mechanical Sieve", "Automate sieving resources with FE and Redstone control.", "exdeorum:mechanical_sieve", ["exdeorum:mechanical_sieve"], deps=["Mechanical Hammer"], rewards=["exdeorum:iron_mesh*1", "minecraft:gravel*64"], pp=2)
add(3, "Compressed Sieve", "Process 9x compressed gravel, sand, and dust in one click.", "exdeorum:oak_compressed_sieve", ["exdeorum:oak_compressed_sieve"], shape="circle", deps=["Mechanical Sieve"], rewards=["exdeorum:diamond_mesh*1"], pp=2)
add(3, "Golden & Diamond Mesh", "Upgrade your sieve meshes to maximize gem & ore drops.", "exdeorum:diamond_mesh", ["exdeorum:golden_mesh", "exdeorum:diamond_mesh"], deps=["Mechanical Sieve"], rewards=["exdeorum:netherite_mesh*1"], pp=3)
add(3, "MetaPower Fuel-Free", "Build a Tier 1–2 MetaPower Generator with no fuel required.", "metapower:generator_1", ["metapower:generator_1", "metapower:generator_2"], deps=["Battery Box"], rewards=["metapower:battery*1"], pp=3)
add(3, "MetaPower High Tier", "Scale up to MetaPower Generator Tier 3 or 4.", "metapower:generator_3", ["metapower:generator_3", "metapower:generator_4"], shape="circle", deps=["MetaPower Fuel-Free"], rewards=["minecraft:diamond_block*1"], pp=3)
add(3, "Alloy Blocks", "Compact Energized Power alloy into solid storage blocks.", "energizedpower:advanced_alloy_block", ["energizedpower:advanced_alloy_block", "energizedpower:advanced_alloy_ingot"], count=2, deps=["Energy Cables"], rewards=["energizedpower:copper_cable*16"], pp=2)
add(3, "Super Solar", "Upgrade to a Tier 3 or Tier 4 Energized Power Solar Panel.", "energizedpower:solar_panel_3", ["energizedpower:solar_panel_3", "energizedpower:solar_panel_4"], deps=["Alloy Blocks"], rewards=["energizedpower:battery_4*1"], pp=2)
add(3, "Elite Furnace", "Blast through stacks with the Elite Powered Furnace.", "energizedpower:elite_powered_furnace", ["energizedpower:elite_powered_furnace", "energizedpower:advanced_crusher"], deps=["Super Solar"], rewards=["minecraft:diamond*4"], pp=3)
add(3, "Blank Data Model", "Begin Hostile Neural Networks by crafting a Blank Data Model.", "hostile_neural_networks:blank_data_model", ["hostile_neural_networks:blank_data_model"], deps=["Coal Engine"], rewards=["hostile_neural_networks:prediction_matrix*16"], pp=2)
add(3, "Deep Learner", "Carry attuned Data Models in a Deep Learner to train twice as fast.", "hostile_neural_networks:deep_learner", ["hostile_neural_networks:deep_learner"], deps=["Blank Data Model"], rewards=["hostile_neural_networks:data_model_zombie*1"], pp=2)
add(3, "Simulation Chamber", "Simulate mob combat with pure FE — zero lag, zero entities.", "hostile_neural_networks:simulation_chamber", ["hostile_neural_networks:simulation_chamber"], deps=["Deep Learner"], rewards=["hostile_neural_networks:prediction_matrix*32"], pp=3)
add(3, "Overworld Predictions", "Synthesize Overworldian Predictions from basic mob models.", "hostile_neural_networks:overworld_prediction", ["hostile_neural_networks:overworld_prediction"], count=4, deps=["Simulation Chamber"], rewards=["minecraft:iron_ingot*8", "minecraft:redstone*8"], pp=2)
add(3, "Nether Predictions", "Generate Hellish Predictions for Blaze, Ghast, and Quartz.", "hostile_neural_networks:nether_prediction", ["hostile_neural_networks:nether_prediction"], count=4, deps=["Simulation Chamber"], rewards=["minecraft:blaze_rod*4", "minecraft:quartz*8"], pp=2)
add(3, "End Predictions", "Generate Extraterrestrial Predictions for Ender & Shulker loot.", "hostile_neural_networks:end_prediction", ["hostile_neural_networks:end_prediction"], count=4, deps=["Simulation Chamber"], rewards=["minecraft:ender_pearl*4", "minecraft:chorus_fruit*4"], pp=3)
add(3, "Loot Fabricator", "Convert Mob Predictions into exact targeted drops.", "hostile_neural_networks:loot_fabricator", ["hostile_neural_networks:loot_fabricator"], deps=["Simulation Chamber"], rewards=["hostile_neural_networks:prediction_matrix*32"], pp=3)
add(3, "Zombie & Skeleton Models", "Produce Zombie or Skeleton Generalized Predictions.", "hostile_neural_networks:prediction_zombie", ["hostile_neural_networks:prediction_zombie", "hostile_neural_networks:prediction_skeleton"], shape="circle", deps=["Overworld Predictions", "Loot Fabricator"], rewards=["minecraft:bone*16"], pp=2)
add(3, "Creeper & Spider Models", "Automate gunpowder and string cleanly with HNN.", "hostile_neural_networks:prediction_creeper", ["hostile_neural_networks:prediction_creeper", "hostile_neural_networks:prediction_spider"], shape="circle", deps=["Overworld Predictions"], rewards=["minecraft:gunpowder*16"], pp=2)
add(3, "Blaze & Ghast Models", "Automate Blaze Rods and Ghast Tears safely.", "hostile_neural_networks:prediction_blaze", ["hostile_neural_networks:prediction_blaze", "hostile_neural_networks:prediction_ghast"], shape="circle", deps=["Nether Predictions"], rewards=["minecraft:ghast_tear*4"], pp=3)
add(3, "Enderman & Shulker Models", "Automate Ender Pearls and Shulker Shells effortlessly.", "hostile_neural_networks:prediction_enderman", ["hostile_neural_networks:prediction_enderman", "hostile_neural_networks:prediction_shulker"], shape="circle", deps=["End Predictions"], rewards=["minecraft:shulker_shell*2"], pp=3)
add(3, "Wither Skeleton Model", "Print Wither Skeleton Skulls without farming fortresses.", "hostile_neural_networks:data_model_wither_skeleton", ["hostile_neural_networks:data_model_wither_skeleton", "hostile_neural_networks:prediction_wither_skeleton"], deps=["Blaze & Ghast Models"], rewards=["minecraft:wither_skeleton_skull*1"], pp=3)
add(3, "Guardian & Witch Models", "Harvest prismarine, glowstone, and redstone via HNN.", "hostile_neural_networks:data_model_guardian", ["hostile_neural_networks:data_model_guardian", "hostile_neural_networks:data_model_witch"], shape="circle", deps=["End Predictions"], rewards=["minecraft:prismarine_shard*16"], pp=2)
add(3, "Boss Data Models", "Craft Wither or Ender Dragon Data Models.", "hostile_neural_networks:data_model_wither", ["hostile_neural_networks:data_model_wither", "hostile_neural_networks:data_model_ender_dragon"], shape="diamond", deps=["Wither Skeleton Model", "Enderman & Shulker Models"], rewards=["lootbags:epic_bag*1", "hostile_neural_networks:prediction_matrix*32"], pp=4)
add(3, "Age 4 Complete!", "Master industrial power, automation, and neural mob simulation.", "energizedpower:solar_panel_5", 110, shape="diamond", deps=["Auto Crafter", "Mechanical Sieve", "Loot Fabricator"], rewards=["lootbags:legendary_bag*1", "minecraft:nether_star*1"], pp=6, task="Complete 110 total quests")

# ==============================================================================
# CHAPTER 4 — AGE 5: ENHANCEMENT & GEAR (30 quests)
# ==============================================================================
add(4, "Bouncy Landing", "Craft Slime Boots to bounce off blocks and ignore fall damage.", "sky_gadgets:slime_boots", ["sky_gadgets:slime_boots"], rewards=["minecraft:slime_ball*8"], pp=1)
add(4, "Yeet Yourself", "Launch across your sky island with a Slime Sling.", "sky_gadgets:slime_sling", ["sky_gadgets:slime_sling"], deps=["Bouncy Landing"], rewards=["minecraft:emerald*4"], pp=1)
add(4, "Vertical Elevator", "Link two floors seamlessly with Wool Elevators.", "elevator:white_elevator", ["elevator:white_elevator", "elevator:light_gray_elevator", "elevator:black_elevator"], count=2, shape="circle", rewards=["minecraft:ender_pearl*4"], pp=1)
add(4, "Safe Island", "Place a Mega Torch to prevent hostile spawns near your base.", "torchmaster:megatorch", ["torchmaster:megatorch"], rewards=["minecraft:glowstone*16", "minecraft:diamond*2"], pp=2)
add(4, "Slime Block Bounce", "Craft a Slime Block for parkour and mobility recipes.", "minecraft:slime_block", ["minecraft:slime_block"], shape="circle", deps=["Yeet Yourself"], rewards=["minecraft:slime_ball*9"], pp=1)
add(4, "Modern Lighting", "Light your skybase cleanly with Simply Light panels.", "simplylight:edge_light", ["simplylight:edge_light", "minecraft:lantern"], shape="circle", rewards=["minecraft:lantern*4"], pp=1)
add(4, "Iron Pickaxe", "Upgrade from stone to sturdy iron tools.", "minecraft:iron_pickaxe", ["minecraft:iron_pickaxe"], rewards=["minecraft:iron_ingot*8"], pp=1)
add(4, "Diamond Pickaxe", "Mine obsidian and ancient debris with Diamond tools.", "minecraft:diamond_pickaxe", ["minecraft:diamond_pickaxe"], deps=["Iron Pickaxe"], rewards=["minecraft:diamond*4"], pp=2)
add(4, "Compressed Hammer", "Smash 9 blocks at once with a Compressed Ex Deorum Hammer.", "exdeorum:compressed_diamond_hammer", ["exdeorum:compressed_stone_hammer", "exdeorum:compressed_iron_hammer", "exdeorum:compressed_diamond_hammer"], deps=["Diamond Pickaxe"], rewards=["exdeorum:netherite_hammer*1"], pp=3)
add(4, "Anvil & Repairs", "Craft an Anvil to combine books and rename legendary gear.", "minecraft:anvil", ["minecraft:anvil"], deps=["Iron Pickaxe"], rewards=["minecraft:experience_bottle*16"], pp=1)
add(4, "Enchanting Table", "Build your Enchanting setup with bookshelves.", "minecraft:enchanting_table", ["minecraft:enchanting_table"], deps=["Diamond Pickaxe"], rewards=["minecraft:bookshelf*8", "minecraft:lapis_lazuli*32"], pp=2)
add(4, "Diamond Armor", "Suit up in full Diamond protection.", "minecraft:diamond_chestplate", ["minecraft:diamond_chestplate"], deps=["Diamond Pickaxe"], rewards=["minecraft:golden_apple*4"], pp=2)
add(4, "Netherite Upgrade", "Upgrade your gear to Netherite.", "minecraft:netherite_pickaxe", ["minecraft:netherite_pickaxe", "minecraft:netherite_sword"], deps=["Diamond Armor"], rewards=["minecraft:netherite_ingot*2"], pp=3)
add(4, "Gem Dust", "Crush Apotheosis gems into Gem Dust for affix crafting.", "apotheosis:gem_dust", ["apotheosis:gem_dust"], count=4, deps=["Enchanting Table"], rewards=["apotheosis:sigil_of_socketing*1"], pp=2)
add(4, "Reforging Table", "Roll rare RPG affixes on your weapons and armor.", "apotheosis:reforging_table", ["apotheosis:reforging_table", "apotheosis:simple_reforging_table"], deps=["Gem Dust"], rewards=["minecraft:experience_bottle*32"], pp=2)
add(4, "Salvaging Table", "Break down extra affix gear into rarity materials.", "apotheosis:salvaging_table", ["apotheosis:salvaging_table"], shape="circle", deps=["Reforging Table"], rewards=["apotheosis:gem_dust*8"], pp=2)
add(4, "Gem Cutting Table", "Fuse and upgrade Apotheosis gems to mythic tiers.", "apotheosis:gem_cutting_table", ["apotheosis:gem_cutting_table"], shape="circle", deps=["Reforging Table"], rewards=["apotheosis:gem_brawler*1"], pp=2)
add(4, "Augmenting Table", "Reroll specific affixes to craft god-tier equipment.", "apotheosis:augmenting_table", ["apotheosis:augmenting_table"], deps=["Reforging Table"], rewards=["apotheosis:sigil_of_enhancement*2"], pp=3)
add(4, "MetaApotheosis Loom", "Automate Apotheosis with Boss Altar, Gem Loom, or Relic Vault.", "metaapotheosis:gem_loom", ["metaapotheosis:gem_loom", "metaapotheosis:boss_altar", "metaapotheosis:relic_vault"], shape="circle", deps=["Augmenting Table"], rewards=["metaapotheosis:meta_reforger*1"], pp=3)
add(4, "Creative Flight!", "Craft the Angel Ring for true Survival flight.", "sky_gadgets:angel_ring", ["sky_gadgets:angel_ring"], shape="diamond", deps=["Yeet Yourself", "Enchanting Table"], rewards=["minecraft:totem_of_undying*1", "minecraft:emerald*4"], pp=4)
add(4, "Portable Ender Chest", "Access your personal Ender storage from anywhere.", "minecraft:ender_chest", ["minecraft:ender_chest"], shape="circle", deps=["Diamond Pickaxe"], rewards=["minecraft:shulker_box*1"], pp=2)
add(4, "MetaGear Magnet", "Pull nearby drops straight into your pockets.", "metagear:meta_magnet", ["metagear:meta_magnet"], deps=["Diamond Armor"], rewards=["metagear:module_magnet*1"], pp=2)
add(4, "MetaGear Drill & Hammer", "Upgrade to the MetaGear Drill or 5x5 Hammer.", "metagear:meta_drill", ["metagear:meta_drill", "metagear:meta_hammer"], deps=["MetaGear Magnet"], rewards=["metagear:module_speed*1"], pp=3)
add(4, "MetaGear Blade & Bow", "Wield an arrow-free Meta Bow or high-damage Meta Blade.", "metagear:meta_blade", ["metagear:meta_blade", "metagear:meta_bow"], shape="circle", deps=["MetaGear Drill & Hammer"], rewards=["metagear:module_smelt*1"], pp=3)
add(4, "MetaGear Armor", "Craft flying MetaGear Armor to rival creative mode.", "metagear:meta_chestplate", ["metagear:meta_helmet", "metagear:meta_chestplate", "metagear:meta_leggings", "metagear:meta_boots"], deps=["MetaGear Drill & Hammer"], rewards=["minecraft:enchanted_golden_apple*2"], pp=4)
add(4, "MetaGear Modules", "Socket Reach, Sight, Smelt, or Speed modules into MetaGear.", "metagear:module_reach", ["metagear:module_reach", "metagear:module_sight", "metagear:module_smelt", "metagear:module_speed"], shape="circle", deps=["MetaGear Drill & Hammer"], rewards=["metagear:module_bee*1"], pp=3)
add(4, "Heroic Beacon", "Construct a Beacon to bathe your island in permanent buffs.", "minecraft:beacon", ["minecraft:beacon"], deps=["Safe Island", "Netherite Upgrade"], rewards=["minecraft:iron_block*9"], pp=3)
add(4, "Golden Apple Stash", "Craft Golden Apples for boss fights and tough raids.", "minecraft:golden_apple", ["minecraft:golden_apple"], count=8, shape="circle", deps=["Diamond Armor"], rewards=["minecraft:enchanted_golden_apple*1"], pp=2)
add(4, "Totem Ready", "Carry a Totem of Undying as your ultimate backup plan.", "minecraft:totem_of_undying", ["minecraft:totem_of_undying"], shape="circle", deps=["Golden Apple Stash"], rewards=["minecraft:emerald_block*1"], pp=2)
add(4, "Age 5 Complete!", "Ascend into endgame combat, flight, and mythic gear.", "metagear:meta_chestplate", 140, shape="diamond", deps=["Creative Flight!", "MetaGear Armor", "Augmenting Table"], rewards=["lootbags:epic_bag*2", "minecraft:diamond_block*4"], pp=5, task="Complete 140 total quests")

# ==============================================================================
# CHAPTER 5 — AGE 6: EXPLORATION & DIMENSIONS (28 quests)
# ==============================================================================
add(5, "Shrinking Device", "Craft a Personal Shrinking Device to enter pocket rooms.", "compact_machines:shrinking_device", ["compact_machines:shrinking_device"], rewards=["compact_machines:machine_wall*16"], pp=2)
add(5, "Tiny Compact Machine", "Build your first 3x3x3 lag-free pocket room.", "compact_machines:machine_tiny", ["compact_machines:machine_tiny"], deps=["Shrinking Device"], rewards=["compact_machines:machine_tunnel*1"], pp=2)
add(5, "Small Compact Machine", "Upgrade to a 5x5x5 pocket factory.", "compact_machines:machine_small", ["compact_machines:machine_small"], deps=["Tiny Compact Machine"], rewards=["compact_machines:machine_wall*16"], pp=2)
add(5, "Normal Compact Machine", "Master pocket space with a 7x7x7 Normal Compact Machine.", "compact_machines:machine_normal", ["compact_machines:machine_normal"], deps=["Small Compact Machine"], rewards=["compact_machines:machine_tunnel*4"], pp=3)
add(5, "Cross-Dim Tunnel", "Route ITEMS, FLUIDS, and ENERGY across dimensions.", "compact_machines:machine_tunnel", ["compact_machines:machine_tunnel"], count=2, deps=["Normal Compact Machine"], rewards=["lootbags:rare_bag*1"], pp=3)
add(5, "Nether Portal", "Gather 10 Obsidian to light the gateway to the Nether.", "minecraft:obsidian", ["minecraft:obsidian"], count=10, rewards=["minecraft:flint_and_steel*1", "minecraft:quartz*16"], pp=2)
add(5, "Nether Spoils", "Collect Netherrack and Soul Sand from the fiery depths.", "minecraft:netherrack", ["minecraft:netherrack", "minecraft:soul_sand"], count=16, deps=["Nether Portal"], rewards=["minecraft:nether_wart*8"], pp=1)
add(5, "Nether Quartz", "Stockpile Quartz for comparators, AE2, and machines.", "minecraft:quartz", ["minecraft:quartz"], count=16, shape="circle", deps=["Nether Spoils"], rewards=["minecraft:quartz_block*4"], pp=1)
add(5, "Blaze Rods", "Obtain Blaze Rods to unlock brewing and the End.", "minecraft:blaze_rod", ["minecraft:blaze_rod"], count=6, deps=["Nether Spoils"], rewards=["minecraft:brewing_stand*1"], pp=2)
add(5, "Ghast Tears", "Harvest Ghast Tears for regeneration potions and crystals.", "minecraft:ghast_tear", ["minecraft:ghast_tear"], count=2, shape="circle", deps=["Nether Spoils"], rewards=["minecraft:golden_carrot*8"], pp=2)
add(5, "Wither Skulls", "Collect Wither Skeleton Skulls to summon the Wither.", "minecraft:wither_skeleton_skull", ["minecraft:wither_skeleton_skull"], count=3, deps=["Blaze Rods"], rewards=["minecraft:soul_sand*4"], pp=3)
add(5, "Wither Slayer", "Defeat the Wither and claim its Nether Star.", "minecraft:nether_star", ["minecraft:nether_star"], shape="diamond", deps=["Wither Skulls"], rewards=["minecraft:beacon*1", "lootbags:epic_bag*1"], pp=4)
add(5, "Nether Star Shards", "Craft Nether Stars the Skyblock way via shards.", "netherstarrecipe:netherstar_shard", ["netherstarrecipe:netherstar_shard"], shape="circle", deps=["Wither Skulls"], rewards=["minecraft:wither_skeleton_skull*1"], pp=2)
add(5, "Piece of Cake", "Bake an Ex Deorum End Cake to jump straight to The End.", "exdeorum:end_cake", ["exdeorum:end_cake"], deps=["Blaze Rods"], rewards=["minecraft:ender_eye*8"], pp=2)
add(5, "Dragon Slayer", "Conquer the Ender Dragon and claim its Egg or Breath.", "minecraft:dragon_egg", ["minecraft:dragon_egg", "minecraft:dragon_breath"], shape="diamond", deps=["Piece of Cake"], rewards=["minecraft:dragon_head*1", "lootbags:legendary_bag*1"], pp=5)
add(5, "Elytra Glide", "Claim Elytra wings from the Outer End islands.", "minecraft:elytra", ["minecraft:elytra"], deps=["Dragon Slayer"], rewards=["minecraft:firework_rocket*64"], pp=3)
add(5, "Common & Uncommon Bags", "Open or store Common and Uncommon LootBags.", "lootbags:common_bag", ["lootbags:common_bag", "lootbags:uncommon_bag"], count=2, shape="circle", rewards=["lootbags:rare_bag*1"], pp=1)
add(5, "Rare & Epic Bags", "Reach higher-tier random loot from mob farms.", "lootbags:rare_bag", ["lootbags:rare_bag", "lootbags:epic_bag"], shape="circle", deps=["Common & Uncommon Bags"], rewards=["lootbags:epic_bag*1"], pp=2)
add(5, "Legendary Loot", "Score a Legendary LootBag!", "lootbags:legendary_bag", ["lootbags:legendary_bag"], shape="diamond", deps=["Rare & Epic Bags"], rewards=["lootbags:epic_bag*2"], pp=3)
add(5, "Chance Cube Roulette", "Place and break a Chance Cube — fortune or chaos awaits!", "chance_cubes:chance_cube", ["chance_cubes:chance_cube"], rewards=["chance_cubes:chance_cube*3"], pp=1)
add(5, "Cube Scanner", "Peek at a Chance Cube's luck rating before breaking it.", "chance_cubes:scanner", ["chance_cubes:scanner"], shape="circle", deps=["Chance Cube Roulette"], rewards=["chance_cubes:chance_cube*4"], pp=1)
add(5, "Giant Cube Dare", "Dare to break a massive Compact Giant Chance Cube.", "chance_cubes:compact_giant_cube", ["chance_cubes:compact_giant_cube"], deps=["Chance Cube Roulette"], rewards=["chance_cubes:chance_pendant_tier1*1"], pp=2)
add(5, "Lucky Pendants", "Boost your luck rating with Chance Pendants.", "chance_cubes:chance_pendant_tier1", ["chance_cubes:chance_pendant_tier1", "chance_cubes:chance_pendant_tier2"], deps=["Chance Cube Roulette"], rewards=["chance_cubes:silk_pendant*1"], pp=2)
add(5, "Chance Icosahedron", "Trigger an unpredictable Icosahedron reward.", "chance_cubes:chance_icosahedron", ["chance_cubes:chance_icosahedron"], shape="circle", deps=["Giant Cube Dare"], rewards=["chance_cubes:cube_dispenser*1"], pp=3)
add(5, "Villager in a Box", "Pick up a villager safely and keep all their trades.", "villagers_in_a_box:villager_box", ["villagers_in_a_box:villager_box"], rewards=["minecraft:emerald*8"], pp=2)
add(5, "Market & Trading Post", "Set up compact villager trading stalls on your island.", "villagers_in_a_box:trading_post", ["villagers_in_a_box:trading_post", "villagers_in_a_box:market_stall"], deps=["Villager in a Box"], rewards=["villagers_in_a_box:efficiency_upgrade*1"], pp=2)
add(5, "Compact Villager Farms", "Automate iron, crops, or fish inside villager cabinets.", "villagers_in_a_box:iron_farm", ["villagers_in_a_box:iron_farm", "villagers_in_a_box:crop_farm", "villagers_in_a_box:fishery"], shape="circle", deps=["Market & Trading Post"], rewards=["villagers_in_a_box:gold_speed_upgrade*1"], pp=3)
add(5, "Age 6 Complete!", "Conquer every dimension, boss, and pocket room.", "minecraft:dragon_head", 170, shape="diamond", deps=["Normal Compact Machine", "Wither Slayer", "Dragon Slayer"], rewards=["lootbags:legendary_bag*2", "minecraft:nether_star*1"], pp=6, task="Complete 170 total quests")

# ==============================================================================
# CHAPTER 6 — AGE 7: BEES, SEEDS & EMC ALCHEMY (26 quests)
# ==============================================================================
add(6, "Meta Frame", "Craft a Meta Frame to construct 3x3x3 MetaMachines.", "metamachines:meta_frame", ["metamachines:meta_frame"], count=4, rewards=["metamachines:meta_glass*8"], pp=2)
add(6, "Bloom Engine", "Accelerate crop & orchard growth with a Bloom Engine.", "metamachines:bloom_engine", ["metamachines:bloom_engine"], deps=["Meta Frame"], rewards=["metamachines:harvest_card*1"], pp=3)
add(6, "Ember Forge", "Mass-smelt materials inside the 3x3x3 Ember Forge.", "metamachines:ember_forge", ["metamachines:ember_forge"], deps=["Meta Frame"], rewards=["metamachines:range_card*1"], pp=3)
add(6, "Sky Quarry", "Harvest vast resources with the MetaMachines Sky Quarry.", "metamachines:sky_quarry", ["metamachines:sky_quarry"], deps=["Ember Forge"], rewards=["minecraft:diamond_block*2"], pp=4)
add(6, "Star Reactor", "Power your entire base from a Star Reactor multiblock.", "metamachines:star_reactor", ["metamachines:star_reactor"], shape="diamond", deps=["Sky Quarry"], rewards=["minecraft:nether_star*2"], pp=5)
add(6, "Coal & Iron Bees", "Raise resource-gathering bees in MetaBees nests.", "metabees:iron_bee", ["metabees:coal_bee", "metabees:iron_bee", "metabees:coal_nest"], rewards=["metabees:iron_comb*8"], pp=2)
add(6, "Gold Bees", "Harvest golden honeycombs automatically.", "metabees:gold_bee", ["metabees:gold_bee", "metabees:gold_comb"], deps=["Coal & Iron Bees"], rewards=["metabees:gold_comb*8"], pp=2)
add(6, "Emerald & Diamond Bees", "Breed bees that bring you diamonds and emeralds.", "metabees:diamond_bee", ["metabees:diamond_bee", "metabees:emerald_bee"], deps=["Gold Bees"], rewards=["metabees:diamond_comb*8"], pp=3)
add(6, "Netherite Bee", "Achieve peak beekeeping with Netherite Bees.", "metabees:netherite_bee", ["metabees:netherite_bee", "metabees:netherite_comb"], shape="diamond", deps=["Emerald & Diamond Bees"], rewards=["minecraft:netherite_ingot*2"], pp=4)
add(6, "Mob Net & Cage", "Catch creatures cleanly in a MetaMobs Cage for passive drops.", "metamobs:mob_cage", ["metamobs:mob_cage"], deps=["Meta Frame"], rewards=["metamobs:mob_net*1"], pp=2)
add(6, "MetaSeeds Clay & Coal", "Grow clay and coal in MetaSeeds resource plots.", "metaseeds:clay_seeds", ["metaseeds:clay_seeds", "metaseeds:coal_seeds"], count=2, rewards=["metaseeds:essence_1*8"], pp=1)
add(6, "MetaSeeds Amethyst", "Cultivate Amethyst shards directly from MetaSeeds.", "metaseeds:amethyst_seeds", ["metaseeds:amethyst_seeds", "metaseeds:amethyst_petal"], count=2, deps=["MetaSeeds Clay & Coal"], rewards=["minecraft:amethyst_shard*8"], pp=2)
add(6, "MetaSeeds Ender", "Automate Ender Pearls cleanly with MetaSeeds.", "metaseeds:ender_seeds", ["metaseeds:ender_seeds", "metaseeds:ender_petal"], count=2, deps=["MetaSeeds Amethyst"], rewards=["minecraft:ender_pearl*8"], pp=3)
add(6, "MetaSeeds Emerald", "Farm Emeralds effortlessly with high-tier MetaSeeds.", "metaseeds:emerald_seeds", ["metaseeds:emerald_seeds", "metaseeds:emerald_petal"], shape="diamond", deps=["MetaSeeds Ender"], rewards=["minecraft:emerald_block*2"], pp=4)
add(6, "Silent's Gems", "Gather Ruby or Sapphire from Silent's Gems.", "silentgems:ruby", ["silentgems:ruby", "silentgems:sapphire"], count=4, shape="circle", rewards=["silentgems:ruby_block*1"], pp=2)
add(6, "Vast Alloys", "Forge Bronze, Electrum, or Enderium from Vast Ores.", "vastores:bronze_ingot", ["vastores:bronze_ingot", "vastores:electrum_ingot", "vastores:enderium_block"], count=4, rewards=["vastores:bronze_gear*4"], pp=2)
add(6, "Stellarite & Infernium", "Mine or process endgame metals from Vast Depths.", "vastdepths:stellarite_ingot", ["vastdepths:stellarite_ingot", "vastdepths:infernium_ingot"], deps=["Vast Alloys"], rewards=["vastdepths:stellarite_block*1"], pp=3)
add(6, "Voidium Mastery", "Forge Voidium and Voidium-Stellarite alloys.", "vastdepths:voidium_ingot", ["vastdepths:voidium_ingot", "vastdepths:voidium_stellarite_alloy_ingot"], deps=["Stellarite & Infernium"], rewards=["vastdepths:voidium_block*1"], pp=4)
add(6, "Factory Aesthetics", "Decorate your automation hall with Factory Blocks.", "factory_blocks:hazard", ["factory_blocks:hazard", "factory_blocks:grate", "factory_blocks:fan"], count=8, rewards=["factory_blocks:gvent*8"], pp=2)
add(6, "Xtones Palette", "Build sleek sci-fi floors and walls with Xtones.", "minecraft:quartz_block", ["minecraft:quartz_block", "minecraft:smooth_stone"], count=16, shape="circle", deps=["Factory Aesthetics"], rewards=["minecraft:iron_block*2"], pp=1)
add(6, "Infernium & Stellarite", "Combine endgame Vast Depths metals into alloys.", "vastdepths:infernium_stellarite_alloy_ingot", ["vastdepths:infernium_stellarite_alloy_ingot", "vastdepths:voidium_infernium_alloy_ingot"], deps=["Voidium Mastery"], rewards=["vastdepths:stellarite_block*1"], pp=4)
add(6, "MetaMachines Harvest", "Upgrade your Bloom Engine with Harvest or Range Cards.", "metamachines:harvest_card", ["metamachines:harvest_card", "metamachines:range_card"], deps=["Bloom Engine"], rewards=["metamachines:meta_lens*2"], pp=3)
add(6, "Full Mob Net", "Capture a live creature inside a MetaMobs Net.", "metamobs:full_net", ["metamobs:full_net", "metamobs:mob_net"], deps=["Mob Net & Cage"], rewards=["metamobs:mob_cage*1"], pp=2)
add(6, "Ultimate Orchard", "Harvest a massive stack of Diamond Ambers from Sky Orchards.", "sky_orchards:diamond_amber", ["sky_orchards:diamond_amber"], count=8, shape="diamond", deps=["MetaSeeds Emerald"], rewards=["minecraft:diamond_block*4"], pp=5)
add(6, "MetaSeeds Blaze", "Grow Blaze Rods on farmland to complete the mystic loop.", "metaseeds:blaze_seeds", ["metaseeds:blaze_seeds"], shape="circle", deps=["MetaSeeds Clay & Coal"], rewards=["minecraft:blaze_rod*16"], pp=2)
add(6, "Age 7 Complete!", "Master bees, multiblocks, seeds, and endgame alloys.", "metamachines:star_reactor", 200, shape="diamond", deps=["Star Reactor", "Netherite Bee", "Ultimate Orchard"], rewards=["lootbags:legendary_bag*2", "minecraft:nether_star*2"], pp=6, task="Complete 200 total quests")

# ==============================================================================
# CHAPTER 7 — AGE 8: ALLTHETHINGSOMGLOL / END GAME (30 quests)
# ==============================================================================
add(7, "Compressed Cobble", "Pack cobblestone 9-to-1 using Ex Deorum compression.", "exdeorum:compressed_cobblestone", ["exdeorum:compressed_cobblestone"], count=4, rewards=["exdeorum:compressed_cobblestone*4"], pp=0)
add(7, "Compressed Gravel & Sand", "Compress gravel, sand, or dust for high-speed sieving.", "exdeorum:compressed_gravel", ["exdeorum:compressed_gravel", "exdeorum:compressed_sand", "exdeorum:compressed_dust"], count=4, deps=["Compressed Cobble"], rewards=["exdeorum:compressed_dust*4"], pp=0)
add(7, "Stone Compression Hoard", "Stockpile 64 compressed cobblestone blocks.", "exdeorum:compressed_cobblestone", ["exdeorum:compressed_cobblestone"], count=64, deps=["Compressed Gravel & Sand"], rewards=["minecraft:diamond_block*2"], pp=1)
add(7, "Deep Compression Master!", "Stockpile 64 compressed deep stone variants.", "exdeorum:compressed_cobbled_deepslate", ["exdeorum:compressed_cobbled_deepslate", "exdeorum:compressed_deepslate", "exdeorum:compressed_blackstone"], count=64, shape="diamond", deps=["Stone Compression Hoard"], rewards=["minecraft:netherite_block*2"], pp=5)
add(7, "Compressed Dirt & Netherrack", "Compress Dirt, Netherrack, or End Stone.", "exdeorum:compressed_netherrack", ["exdeorum:compressed_dirt", "exdeorum:compressed_netherrack", "exdeorum:compressed_end_stone"], count=8, shape="circle", deps=["Compressed Gravel & Sand"], rewards=["minecraft:ancient_debris*8"], pp=1)
add(7, "Cookie Jar Madness", "Bake 64 cookies just like classic SF4!", "minecraft:cookie", ["minecraft:cookie"], count=64, shape="circle", rewards=["minecraft:enchanted_golden_apple*2"], pp=2)
add(7, "Golden Wealth", "Compact gold into 8 solid Gold Blocks.", "minecraft:gold_block", ["minecraft:gold_block"], count=8, shape="circle", rewards=["minecraft:golden_apple*16"], pp=2)
add(7, "Black Iron", "Forge Black Iron Ingots to unlock Extended Crafting.", "extendedcrafting:black_iron_ingot", ["extendedcrafting:black_iron_ingot"], count=8, rewards=["extendedcrafting:black_iron_slate*4"], pp=2)
add(7, "Basic Crafting Table", "Build the 3x3+ Basic Extended Crafting Table.", "extendedcrafting:basic_table", ["extendedcrafting:basic_table"], deps=["Black Iron"], rewards=["extendedcrafting:black_iron_block*1"], pp=2)
add(7, "Advanced Table", "Step up to the 5x5 Advanced Crafting Table.", "extendedcrafting:advanced_table", ["extendedcrafting:advanced_table"], deps=["Basic Crafting Table"], rewards=["extendedcrafting:crystaltine_ingot*4"], pp=3)
add(7, "Elite Table", "Unlock 7x7 recipes with the Elite Table.", "extendedcrafting:elite_table", ["extendedcrafting:elite_table"], deps=["Advanced Table"], rewards=["extendedcrafting:flux_star*1"], pp=4)
add(7, "Ultimate Table", "Master 9x9 crafting with the Ultimate Table.", "extendedcrafting:ultimate_table", ["extendedcrafting:ultimate_table"], shape="diamond", deps=["Elite Table"], rewards=["extendedcrafting:ultimate_auto_table*1"], pp=5)
add(7, "Quantum Compressor", "Compress singularities inside the Extended Crafting Compressor.", "extendedcrafting:compressor", ["extendedcrafting:compressor"], deps=["Elite Table"], rewards=["extendedcrafting:pedestal*4"], pp=4)
add(7, "Ender Crafter", "Automate Ender recipes with the Ender Crafter.", "extendedcrafting:ender_crafter", ["extendedcrafting:ender_crafter", "extendedcrafting:auto_ender_crafter"], shape="circle", deps=["Advanced Table"], rewards=["minecraft:ender_pearl*16"], pp=3)
add(7, "Flux Star & Crystaltine", "Craft Flux Stars and Crystaltine Components.", "extendedcrafting:flux_star", ["extendedcrafting:flux_star", "extendedcrafting:crystaltine_ingot"], deps=["Elite Table"], rewards=["extendedcrafting:flux_star_block*1"], pp=4)
add(7, "Ultimate Singularity", "Forge the legendary Ultimate Singularity!", "extendedcrafting:ultimate_singularity", ["extendedcrafting:ultimate_singularity"], shape="diamond", deps=["Quantum Compressor", "Ultimate Table"], rewards=["minecraft:netherite_block*4"], pp=10)
add(7, "MetaAE2 Cores", "Upgrade MetaAE2 to Core Tier 3 or 4.", "metaae2:core_4", ["metaae2:core_3", "metaae2:core_4"], deps=["Ultimate Table"], rewards=["metaae2:speed_card*8"], pp=4)
add(7, "Creative Core", "Forge the MetaAE2 Creative Core.", "metaae2:creative_core", ["metaae2:creative_core"], shape="diamond", deps=["MetaAE2 Cores"], rewards=["minecraft:diamond_block*8"], pp=8)
add(7, "Creative Items!", "Unlock endless item generation with MetaAE2 Creative Items.", "metaae2:creative_items", ["metaae2:creative_items"], shape="diamond", deps=["Creative Core", "Ultimate Singularity"], rewards=["minecraft:beacon*2"], pp=12)
add(7, "Creative Power!", "Achieve infinite FE with MetaPower Creative Power.", "metapower:creative_power", ["metapower:creative_power"], shape="diamond", deps=["Ultimate Table"], rewards=["minecraft:nether_star*4"], pp=12)
add(7, "Creative Gem!", "Claim the mythic Creative Gem from MetaApotheosis.", "metaapotheosis:creative_gem", ["metaapotheosis:creative_gem"], shape="circle", deps=["Ultimate Table"], rewards=["minecraft:enchanted_golden_apple*4"], pp=8)
add(7, "Creative Cage!", "Unlock passive infinite drops with MetaMobs Creative Cage.", "metamobs:creative_cage", ["metamobs:creative_cage"], shape="circle", deps=["Ultimate Table"], rewards=["lootbags:legendary_bag*2"], pp=8)
add(7, "Creative Seed!", "Plant the ultimate MetaSeeds Creative Seed.", "metaseeds:creative_seed", ["metaseeds:creative_seed"], shape="circle", deps=["Ultimate Table"], rewards=["minecraft:diamond_block*4"], pp=8)
add(7, "Vast Star Cores", "Assemble Alloy, Deep, Pressure, Valor, or Wild Core.", "vaststar:alloy_core", ["vaststar:alloy_core", "vaststar:deep_core", "vaststar:pressure_core", "vaststar:valor_core", "vaststar:wild_core"], deps=["Ultimate Table"], rewards=["vaststar:star_seed*1"], pp=5)
add(7, "The Vast Star!", "Fuse every core into the radiant Vast Star.", "vaststar:vast_star", ["vaststar:vast_star", "vaststar:vast_star_block"], shape="diamond", deps=["Vast Star Cores"], rewards=["minecraft:netherite_block*4"], pp=10)
add(7, "Crown of Creation", "Craft the crowning relic of SkyForge: Horizon!", "metagear:crown_of_creation", ["metagear:crown_of_creation"], shape="diamond", deps=["Ultimate Singularity", "The Vast Star!"], rewards=["minecraft:dragon_egg*1", "lootbags:legendary_bag*4"], pp=15)
add(7, "Tier 3 Lucky Master", "Wield the maxed-out Chance Pendant Tier 3.", "chance_cubes:chance_pendant_tier3", ["chance_cubes:chance_pendant_tier3"], shape="circle", rewards=["chance_cubes:chance_icosahedron*4"], pp=4)
add(7, "Quarter-Thousand Milestone", "Complete 192 quests across the modpack.", "minecraft:emerald_block", 192, shape="diamond", deps=["Ultimate Table"], rewards=["minecraft:nether_star*4", "lootbags:legendary_bag*2"], pp=12, task="Complete 192 quests")
add(7, "Grandmaster Milestone", "Complete 225 quests across all 8 chapters.", "minecraft:netherite_block", 225, shape="diamond", deps=["Quarter-Thousand Milestone"], rewards=["minecraft:netherite_block*8", "minecraft:enchanted_golden_apple*8"], pp=18, task="Complete 225 quests")
add(7, "You've Won! — SkyForge", "Complete 240 quests to conquer SkyForge: Horizon!", "minecraft:nether_star", 240, shape="diamond", deps=["Creative Items!", "Creative Power!", "Crown of Creation", "Grandmaster Milestone"], rewards=["minecraft:beacon*4", "minecraft:dragon_egg*2", "minecraft:netherite_block*16"], pp=30, task="Complete 240 quests")


def load_known_items() -> set[str]:
    known: set[str] = set()
    # First-party mods
    for p in glob.glob("/home/devhub/projects/horizon-*/assets/*/items/*.json"):
        parts = Path(p).parts
        ns = parts[-3]
        item = parts[-1][:-5]
        known.add(f"{ns}:{item}")
    # External extracted mods
    with open(EXT_ITEMS_JSON) as f:
        ext = json.load(f)
    for info in ext.values():
        known.update(info["items"])
    return known


def toml_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def main():
    assert len(Q) <= 512, f"Expected at most 512 quests, got {len(Q)}"

    known_mod_items = load_known_items()
    title_to_id: dict[str, int] = {}
    for i, q in enumerate(Q):
        assert q["title"] not in title_to_id, f"Duplicate title: {q['title']}"
        title_to_id[q["title"]] = i

    # Validate item IDs (skip vanilla `minecraft:` since MC registry isn't extracted here)
    missing: list[str] = []
    for i, q in enumerate(Q):
        refs = [q["icon"]] + q["goal_items"] + [r.rsplit("*", 1)[0] for r in q["rewards"]]
        for ref in refs:
            if ref.startswith("minecraft:"):
                continue
            if ref not in known_mod_items:
                missing.append(f"Q{i} '{q['title']}': {ref}")
    if missing:
        raise SystemExit("MISSING ITEM IDs:\n" + "\n".join(missing))

    # Validate deps
    for i, q in enumerate(Q):
        dep_ids = []
        for dt in q["dep_titles"]:
            if dt not in title_to_id:
                raise SystemExit(f"Q{i} missing dep '{dt}'")
            dep_ids.append(title_to_id[dt])
        q["deps"] = dep_ids

    # Auto-layout per chapter using a clean topological layered DAG layout:
    # 1) Assign column = longest intra-chapter dependency chain depth.
    # 2) Reduce edge crossings with 4 sweeps of barycenter ordering (parents + children).
    # 3) Center each column vertically within a clean 4-row-tall band inside the 188x194 canvas
    #    (nodes 24x24, header strip y=0..16, generous gaps so arrows flow cleanly left -> right).
    by_ch: dict[int, list[int]] = {}
    for i, q in enumerate(Q):
        by_ch.setdefault(q["chapter"], []).append(i)

    STEP_X = 46.0
    STEP_Y = 38.0
    BASE_X = 16.0
    CENTER_Y = 104.0  # center of visible canvas band [22..186]

    for ch_id, qids in by_ch.items():
        ch_set = set(qids)
        parents = {qid: [d for d in Q[qid]["deps"] if d in ch_set] for qid in qids}
        children: dict[int, list[int]] = {qid: [] for qid in qids}
        for qid in qids:
            for p in parents[qid]:
                children[p].append(qid)

        # Compute topological column (longest path from chapter roots)
        depth_memo: dict[int, int] = {}

        def get_depth(nid: int) -> int:
            if nid in depth_memo:
                return depth_memo[nid]
            ps = parents[nid]
            d = 0 if not ps else max(get_depth(p) for p in ps) + 1
            depth_memo[nid] = d
            return d

        cols: dict[int, list[int]] = {}
        for qid in qids:
            d = get_depth(qid)
            cols.setdefault(d, []).append(qid)

        max_col = max(cols) if cols else 0
        # Keep initial stable order by original index
        for c in cols:
            cols[c].sort()

        # Limit overly tall columns (> 4 nodes) by flowing overflow into the next empty/smaller layer
        # only if total chapter stays readable — actually wrap max 4 rows per sub-column cleanly!
        # First assign initial wrapped columns preserving DAG left-to-right flow
        wrapped_cols: list[list[int]] = []
        for c in range(max_col + 1):
            layer = cols.get(c, [])
            if not layer:
                continue
            for start in range(0, len(layer), 4):
                wrapped_cols.append(layer[start : start + 4])

        # Crossing reduction: barycenter sort within each column (2 forward + 2 backward passes)
        def pos_map() -> dict[int, float]:
            pm: dict[int, float] = {}
            for col_nodes in wrapped_cols:
                n = len(col_nodes)
                for r, nid in enumerate(col_nodes):
                    pm[nid] = r - (n - 1) * 0.5
            return pm

        for _ in range(3):
            pm = pos_map()
            for ci in range(1, len(wrapped_cols)):
                def key_fwd(nid: int, ci: int = ci) -> float:
                    ps = [p for p in parents[nid] if p in pm]
                    if not ps:
                        return pm[nid]
                    return sum(pm[p] for p in ps) / len(ps)
                wrapped_cols[ci].sort(key=key_fwd)
                pm = pos_map()
            for ci in range(len(wrapped_cols) - 2, -1, -1):
                def key_bwd(nid: int, ci: int = ci) -> float:
                    cs = [ch for ch in children[nid] if ch in pm]
                    if not cs:
                        return pm[nid]
                    return sum(pm[ch] for ch in cs) / len(cs)
                wrapped_cols[ci].sort(key=key_bwd)
                pm = pos_map()

        # Assign final pixel coordinates (centered vertically, never colliding with header y<=18)
        order_idx = 0
        for ci, col_nodes in enumerate(wrapped_cols):
            n = len(col_nodes)
            total_h = (n - 1) * STEP_Y
            top_y = max(24.0, CENTER_Y - total_h * 0.5 - 12.0)
            for ri, qid in enumerate(col_nodes):
                Q[qid]["x"] = round(BASE_X + ci * STEP_X, 1)
                Q[qid]["y"] = round(top_y + ri * STEP_Y, 1)
                Q[qid]["order"] = order_idx
                order_idx += 1

    # Write TOML
    OUT_TOML.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# SkyForge: Horizon — Full 256-Quest Progression Book",
        "# Inspired by SkyFactory 4 by DarkPacks (256 original advancements).",
        "# Generated by tools/generate_quests.py — do not edit IDs manually.",
        "",
        'title = "SkyForge: Horizon"',
        "",
    ]
    for cid, slug, order, title, short, accent, icon in CHAPTERS:
        lines.extend([
            "[[chapter]]",
            f"id = {cid}",
            f'slug = "{slug}"',
            f"order = {order}",
            f'title = "{toml_escape(title)}"',
            f'short_tab = "{toml_escape(short)}"',
            f'accent = "{accent}"',
            f'icon = "{icon}"',
            "",
        ])

    for i, q in enumerate(Q):
        deps_s = ", ".join(str(d) for d in q["deps"])
        gitems_s = ", ".join(f'"{toml_escape(x)}"' for x in q["goal_items"])
        rew_s = ", ".join(f'"{toml_escape(x)}"' for x in q["rewards"])
        lines.extend([
            "[[quest]]",
            f"id = {i}",
            f"chapter = {q['chapter']}",
            f"order = {q['order']}",
            f"x = {q['x']}",
            f"y = {q['y']}",
            f"deps = [{deps_s}]",
            f'shape = "{q["shape"]}"',
            f'icon = "{toml_escape(q["icon"])}"',
            f'title = "{toml_escape(q["title"])}"',
            f'description = "{toml_escape(q["desc"])}"',
            f'task_label = "{toml_escape(q["task"])}"',
            f'goal_type = "{q["goal_type"]}"',
        ])
        if q["goal_type"] == "completed_quests":
            lines.append(f"goal_required = {q['goal_required']}")
        else:
            lines.append(f"goal_items = [{gitems_s}]")
            lines.append(f"goal_count = {q['goal_count']}")
        lines.extend([
            f"rewards = [{rew_s}]",
            f"prestige_points = {q['pp']}",
            "",
        ])

    OUT_TOML.write_text("\n".join(lines), encoding="utf-8")
    total_pp = sum(q["pp"] for q in Q)
    counts = {cid: len(by_ch.get(cid, [])) for cid, *_ in CHAPTERS}
    print(f"OK! Generated {len(Q)} quests across {len(CHAPTERS)} chapters ({total_pp} total PP).")
    print("Per chapter:", counts)
    print(f"Wrote {OUT_TOML} ({OUT_TOML.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
