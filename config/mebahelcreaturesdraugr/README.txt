Mebahel's Creatures - Draugr Invasion: configuration
====================================================

EASIEST WAY: in game, Options > Mebahel Mods > Draugr Invasion > Configure. Every value below can be changed there, with
explanations, defaults and valid ranges (only ADDING new weapons or structures from other mods needs the files).
On a server only operators can save; changes are applied at once and written to these files, except the weapon and armor
stats (restart_required/), applied when the game (or the server) restarts: the screen asks before saving them.

The files are grouped by topic:
  general.json                       shared Draugr chest, raid difficulty that grows with progress, debug logs
  creatures/stats.json               one block per creature: health, armor, toughness, damage, resistances, parry...
  creatures/spawns.json              natural spawn frequency
  creatures/behavior.json            Skeletal Dragon: search for a lost target, what it may do to blocks
  creatures/dragon_priest.json       the three fighting styles of the Dragon Priest
  creatures/draugr_gear.json         weapons and bows carried by the Draugr
  magic/destruction.json             staff spells and creature spells
  magic/lightning_effects.json       extra effects of lightning
  magic/alteration.json              Iron Flesh and Ebony Flesh staffs
  magic/conjuration.json             how long summoned atronachs stay
  magic/traps.json                   spellcaster traps (player and dungeon)
  raids/waves.json                   raid waves
  world/structure_exclusion/*.json   keep structures apart                (new chunks only)
  restart_required/equipment.json    weapon, bow and armor stats          (read once when the game starts)

Units: health in health points (2 = 1 heart); *Percent from 0 to 100; *Seconds in seconds; *Ticks in game ticks (20 = 1 second).
After editing a file by hand, /reload (or a save from the in-game screen) applies it, except the files in restart_required/
(restart the game). A value out of range is set to the nearest limit, a missing one gets its current value, and the file is
rewritten. A file that is not valid JSON (a missing comma...) is left untouched and ignored: a copy is saved next to it as .broken
and the log says so.
Files of versions before 3.1 (all in one folder) are moved to this layout automatically; the old files are kept in
old_config_backup/ and are no longer read.

general.json
------------
  General settings. Can also be edited in game: Options > Mebahel Mods > Draugr Invasion.
  sharedDraugrChest: default true
  raidsScaleWithProgress: default true
  debug.searchBehaviorLog: default false
  debug.skeletalDragonNavigationLog: default false
  raidsScaleWithProgress: when true, raids use the "nether" waves once a player has been to the Nether and the "end" waves
  once a player has been to the End (raids/waves.json); when false, only the "normal" waves are used.

creatures/stats.json
--------------------
  One block per creature. health in health points (2 = 1 heart), armor 0-30 (Minecraft caps it at 30), toughness 0-20, damage in health points, *Percent values from 0 to 100. Applied when the config is saved in game or after /reload.
  draugr.health: default 30 (1 to 100000)
  draugr.armor: default 5 (0 to 1024)
  draugr.toughness: default 0.0 (0 to 20)
  draugr.meleeDamage: default 6.0 (0 to 100)
  draugr.blockChanceMinPercent: default 8.0 (0.01 to 100)
  draugr.blockChanceLowHealthPercent: default 16.0 (0.01 to 100)
  draugr.potionChancePercent: default 5.0 (0.01 to 100)
  draugr_archer.health: default 30 (1 to 100000)
  draugr_archer.armor: default 3 (0 to 1024)
  draugr_archer.toughness: default 0.0 (0 to 20)
  draugr_archer.bonusArrowDamage: default 0.0 (0 to 100)
  draugr_wight.health: default 34 (1 to 100000)
  draugr_wight.armor: default 5 (0 to 1024)
  draugr_wight.toughness: default 0.0 (0 to 20)
  draugr_wight.meleeDamage: default 6.0 (0 to 100)
  draugr_scourge.health: default 38 (1 to 100000)
  draugr_scourge.armor: default 3 (0 to 1024)
  draugr_scourge.toughness: default 0.0 (0 to 20)
  draugr_overlord.health: default 400 (1 to 100000)
  draugr_overlord.armor: default 15 (0 to 1024)
  draugr_overlord.toughness: default 7.0 (0 to 20)
  draugr_overlord.meleeDamage: default 12.0 (0 to 100)
  draugr_overlord.spinDamage: default 10.0 (0 to 100)
  draugr_overlord.groundStrikeDamage: default 20.0 (0 to 100)
  draugr_overlord.blockChanceMinPercent: default 10.0 (0.01 to 100)
  draugr_overlord.blockChanceLowHealthPercent: default 20.0 (0.01 to 100)
  draugr_overlord.magicResistancePercent: default 15 (0 to 100)
  infernal_draugr.health: default 42 (1 to 100000)
  infernal_draugr.armor: default 6 (0 to 1024)
  infernal_draugr.toughness: default 4.0 (0 to 20)
  infernal_draugr.meleeDamage: default 7.0 (0 to 100)
  infernal_draugr.fireboltDamage: default 8.0 (0 to 100)
  infernal_draugr.meleeDodgeChancePercent: default 10 (0.01 to 100)
  skeleton_warrior.health: default 26 (1 to 100000)
  skeleton_warrior.armor: default 4 (0 to 1024)
  skeleton_warrior.toughness: default 0.0 (0 to 20)
  skeleton_warrior.meleeDamage: default 5.0 (0 to 100)
  skeleton_warrior_head.health: default 8 (1 to 100000)
  skeleton_warrior_head.armor: default 2 (0 to 1024)
  skeleton_warrior_head.toughness: default 0.0 (0 to 20)
  flame_atronach.health: default 32 (1 to 100000)
  flame_atronach.armor: default 4 (0 to 1024)
  flame_atronach.toughness: default 0.0 (0 to 20)
  flame_atronach.damage: default 8.0 (0 to 100)
  flame_atronach.fireResistancePercent: default 66 (0 to 100)
  storm_atronach.health: default 80 (1 to 100000)
  storm_atronach.armor: default 9 (0 to 1024)
  storm_atronach.toughness: default 5.0 (0 to 20)
  storm_atronach.meleeDamage: default 9.0 (0 to 100)
  storm_atronach.lightningBurstDamage: default 16.0 (0 to 100)
  storm_atronach.lightningResistancePercent: default 66 (0 to 100)
  skeletal_dragon.health: default 500 (1 to 100000)
  skeletal_dragon.armor: default 12 (0 to 1024)
  skeletal_dragon.toughness: default 7.0 (0 to 20)
  skeletal_dragon.baseMeleeDamage: default 16.0 (0 to 100)
  skeletal_dragon.magicResistancePercent: default 35 (0 to 100)
  dragon_priest.health: default 280 (1 to 100000)
  dragon_priest.armor: default 13 (0 to 1024)
  dragon_priest.toughness: default 7.0 (0 to 20)
  dragon_priest.magicResistancePercent: default 25 (0 to 100)
  Notes: the Draugr parry chances (draugr.blockChance*) are also used by the Draugr Wight. A parry chance grows from its Min
  value (full health) to its LowHealth value (low health). skeletal_dragon.baseMeleeDamage is scaled per attack: bite x1.125,
  wing swipe x1, tail whip x1.25, flame or frost shower x0.375 every 8 ticks. storm_atronach.meleeDamage: its power attack
  does 1.6 times more. A spell (Frostbite, Ice Spike...) does the same damage whoever casts it: see magic/destruction.json.

creatures/spawns.json
---------------------
  Natural spawn frequency of each creature: 0 disables it, 10 is the normal frequency.
  draugr: default 10 (0 to 10)
  draugr_archer: default 10 (0 to 10)
  draugr_wight: default 10 (0 to 10)
  draugr_scourge: default 10 (0 to 10)
  skeleton_warrior: default 10 (0 to 10)
  flame_atronach: default 10 (0 to 10)
  infernal_draugr: default 10 (0 to 10)

creatures/behavior.json
-----------------------
  How creatures search for a lost target, and what the Skeletal Dragon may do to blocks (block changes also need the mobGriefing game rule).
  search.enabled: default true
  search.durationSeconds: default 20 (1 to 600)
  search.hearingRangeBlocks: default 12 (1 to 64)
  search.sightRangeBlocks: default 24 (1 to 128)
  skeletalDragon.breaksBlocksWhenStuck: default true
  skeletalDragon.maxBlockHardness: default 3.5 (0 to 100)
  skeletalDragon.elementalAttacksChangeBlocks: default true

magic/lightning_effects.json
----------------------------
  Extra effects of the lightning spells (staffs, creatures, traps).
  chargesCreepers: default true
  drainsMana: default true
  manaDrainedPerDamage: default 0.55 (0 to 10)
  cooksDrops: default true

magic/alteration.json
---------------------
  Alteration staffs: Iron Flesh and Ebony Flesh (Ebony Flesh is also used by the Dragon Priest). Seconds and percentages.
  ironFlesh.durationSeconds: default 20 (0 to 3600)
  ironFlesh.cooldownSeconds: default 30 (0 to 3600)
  ironFlesh.damageReductionPercent: default 15 (0 to 100)
  ironFlesh.projectileParryPercent: default 50 (0 to 100)
  ebonyFlesh.durationSeconds: default 20 (0 to 3600)
  ebonyFlesh.cooldownSeconds: default 45 (0 to 3600)
  ebonyFlesh.damageReductionPercent: default 25 (0 to 100)
  ebonyFlesh.projectileParryPercent: default 100 (0 to 100)

magic/conjuration.json
----------------------
  Conjuration: how long a summoned atronach stays, whether summoned by a staff or by a creature (seconds).
  flameAtronachDurationSeconds: default 120 (1 to 100000)
  stormAtronachDurationSeconds: default 120 (1 to 100000)

creatures/dragon_priest.json
----------------------------
  The staff the Dragon Priest holds changes how he fights. One entry per staff: chainLightning (the ARTILLERIST: keeps his
  distance), lightningCloak (the BRAWLER: charges in, opens with the cloak) and stormAtronach (the SUMMONER: stays behind his
  atronach). A "Factor" multiplies the usual value (1 = unchanged, smaller = more often / shorter / easier).
  distances: approach (he walks towards his target beyond this many blocks), retreat (he backs off under it),
    retreatBonusWithoutAtronach (summoner: extra retreat once his atronach is gone)
  spellRhythm: chainCooldownFactor, sparksCooldownFactor, cloakCooldownFactor (smaller = he casts that spell more often)
  spellChoice: chainWeight, sparksWeight (how likely each is picked from afar); sparksWeightWhileAtronachAlive (summoner)
  chainLightning (artillerist): jumps; salvoSizeBelow65PercentHealth / salvoSizeBelow35PercentHealth (casts in a row)
  thunderStep (artillerist): triggerDistance (blocks, 0 = never), cooldownTicks, minArrivalDistance / maxArrivalDistance
  lightningCloak: castDelayFactor; brawler only: radius (blocks), durationFactor
  ebonyflesh: triggerThresholdFactor (smaller = he covers himself more easily); brawler only: durationFactor, cooldownFactor
  atronachs (summoner): maxAtOnce (1 or 2), secondOneBelowHealth (0 to 1: below this share of his health, two atronachs)

creatures/draugr_gear.json
--------------------------
  The weapon each Draugr and Draugr Wight carries, picked at spawn from "weapons" (item id of any mod + weight: chance =
  weight / sum of the weights), and the bow of the Draugr Archer from "bows". An unknown id (mod not installed) is ignored.
  dropChance: chance (0 to 1) that the weapon is dropped on death.
  damageShare: share of the difference between the weapon's damage and referenceDamage (the Draugr sword) added to the
    Draugr's damage; maxDamageShift caps that difference (in damage points, both ways).
  scale (optional, per entry): size in the hand; 0 or absent = the default size. A weight of 0 keeps the entry but never picks it.

magic/destruction.json
----------------------
  Destruction spells, in two sections. "staffs": the spell cast by a player with a staff (sparks, chainLightning, lightningCloak,
  frostBite, iceSpike), each with damage (per pulse for sparks, frostBite and lightningCloak; per projectile for iceSpike; on
  the first target for chainLightning, each jump does 20% less; 0 to 1000), cooldownTicks (0 to 72000) and armorPenetration
  (share of the target's armor the spell ignores, 0 to 100; protection enchantments and resistance always apply).
  "creatures": the same spells cast by creatures and dungeon traps, with armorPenetration only (the damage is the same).
  Defaults (damage / cooldown / armorPenetration): sparks 6 / 40 / 80, chainLightning 14 / 50 / 80, lightningCloak 2.5 / 600 / 80,
  frostBite 6 / 40 / 80, iceSpike 14 / 40 / 80. Creature spells: 15.

magic/traps.json
----------------
  "playerTraps" and "dungeonTraps": firebolt, frostbite, frostSpike, sparks, chainLightning. Each has damage (0 to 100), range
  (blocks, 1 to 128), cooldownTicks (1 to 72000) and armorPenetration (0 to 100); player traps also have soulsPerShot.
  The damage of sparks and chainLightning traps is the spell damage (magic/destruction.json): their damage field is ignored.
  "unlockLevels": experience levels to unlock each spell on a player Spellcaster Trap (creative players unlock for free).

raids/waves.json
----------------
  "normalDifficultyWaves", "netherDifficultyWaves", "endDifficultyWaves": one entry per wave (add or remove entries to change
  the number of waves; at least one). The nether and end lists are used only when general.json raidsScaleWithProgress is true.
  mobCount: how many regular enemies the wave spawns (0 to 500).
  draugrWeight, skeletonWarriorWeight, draugrArcherWeight, draugrWightWeight, draugrScourgeWeight: RELATIVE weights deciding
    which regular enemies they are (15 and 5 = three times more of the first; 0 removes that enemy from the wave).
  overlordCount, dragonPriestCount, skeletalDragonCount: bosses added ON TOP of mobCount.
  Every wave must spawn at least one creature (mobCount above 0 with a weight above 0, or a boss).

restart_required/equipment.json  (restart the game after a change)
------------------------------------------------------------------
  Attack, durability and enchantability of every weapon, bow and armor piece of the mod. On a server, keep the same file on the
  server and on the clients (the clients use it for tooltips and durability bars).
  weapons: attackDamage (0 to 1000), durability (1 to 100000), enchantability (0 to 100)
  bows: arrowDamageBonus, durability, enchantability
  armor: durability, protection (0 to 30), enchantability, toughness (0 to 20), knockbackResistance (0 to 1)

world/structure_exclusion/  (new chunks only)
---------------------------------------------
  One file per structure of the mod: "structure" (its id) and "exclusions", a list of { "structure": "<id>", "chunks": <0 to 128> }.
  The structure is NOT generated within that many chunks of a spot where a listed structure (of any mod) can generate; 0 disables
  an entry. Empty the list to disable all; a deleted file is recreated with the defaults. Do not make two structures avoid each
  other. Applied after /reload or a save from the in-game screen, to chunks generated afterwards.
