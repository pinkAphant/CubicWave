# Mega Wishlist Queue Summary

- **Total unique items:** 3599
- **Kimi shards (12 items/shard):** 300
- **Cross-part / catalog collisions dropped:** 1

## Source Parts

| Part File | Unique Items |
|---|---:|
| `part_01_holidays_parties.jsonl` | 360 |
| `part_02_drawer_nightstand_weird.jsonl` | 360 |
| `part_03_smoke_bar_vice_lounge.jsonl` | 360 |
| `part_04_vehicles_garage_roadtrip.jsonl` | 360 |
| `part_05_fantasy_rpg_alchemy.jsonl` | 360 |
| `part_06_wasteland_rust_scifi_tech.jsonl` | 359 |
| `part_07_hobbies_food_pets_cozy.jsonl` | 360 |
| `part_08_world_festivals_cultural.jsonl` | 360 |
| `part_09_seasonal_decor_holidays.jsonl` | 360 |
| `part_10_live_events_carnival_sports.jsonl` | 360 |

## Category Breakdown

| Category | Count |
|---|---:|
| `auto_garage` | 200 |
| `smoke_shop` | 180 |
| `junk_drawer` | 130 |
| `carnival_fair` | 120 |
| `concert_stage` | 120 |
| `sports_awards` | 120 |
| `vehicles` | 120 |
| `vice_lounge` | 100 |
| `seasonal_halloween` | 95 |
| `holidays_christmas` | 85 |
| `bar` | 80 |
| `novelty_decor` | 80 |
| `seasonal_thanksgiving` | 70 |
| `seasonal_valentine` | 70 |
| `parties_birthday_nye` | 65 |
| `seasonal_easter` | 65 |
| `music_gear` | 62 |
| `cozy_garden` | 60 |
| `festival_carnival_global` | 60 |
| `festival_diwali_holi` | 60 |
| `festival_european_folk` | 60 |
| `holidays_halloween` | 60 |
| `pets_habitats` | 60 |
| `seasonal_july4` | 60 |
| `sports_outdoor` | 60 |
| `street_food` | 60 |
| `maker_craft` | 58 |
| `festival_dia_de_los_muertos` | 50 |
| `festival_japanese_matsuri` | 50 |
| `festival_lunar_new_year` | 50 |
| `holidays_thanksgiving` | 45 |
| `nightstand_tech` | 40 |
| `street_exterior` | 40 |
| `holidays_easter_spring` | 35 |
| `holidays_valentines` | 35 |
| `parties_festival_booths` | 35 |
| `festival_global_cultural` | 30 |
| `personal_care` | 30 |
| `bathroom_hygiene` | 20 |
| `bedroom_storage` | 20 |
| `desk_clutter` | 20 |
| `lighting` | 20 |
| `airlock_ventilation` | 15 |
| `alchemy_stills` | 15 |
| `apothecary_props` | 15 |
| `arcane_contraptions` | 15 |
| `armor_weapon_racks` | 15 |
| `blacksmith_smithy` | 15 |
| `codelock_hatch` | 15 |
| `crt_terminal` | 15 |
| `cryo_autodoc` | 15 |
| `crypt_traps` | 15 |
| `crystal_nodes` | 15 |
| `druid_shrines` | 15 |
| `dungeon_lighting` | 15 |
| `fantasy_altars` | 15 |
| `fantasy_obelisks` | 15 |
| `fusion_power_core` | 15 |
| `geiger_sensor` | 15 |
| `generator_trailer` | 15 |
| `guild_banners` | 15 |
| `hazmat_rad_gear` | 15 |
| `merchant_carts` | 15 |
| `monster_trophies` | 15 |
| `oscilloscope_lab` | 15 |
| `pirate_nautical` | 15 |
| `potion_racks` | 15 |
| `recycler_bench` | 15 |
| `retro_audio_media` | 15 |
| `retro_office_lab` | 15 |
| `robotics_drones` | 15 |
| `rpg_helmets` | 15 |
| `rpg_shields` | 15 |
| `salvage_lighting` | 15 |
| `sat_dish_comms` | 15 |
| `scrap_fort` | 15 |
| `scrap_weapons_turrets` | 15 |
| `security_checkpoints` | 15 |
| `spell_lecterns` | 15 |
| `tape_server_rack` | 15 |
| `tavern_props` | 15 |
| `training_targets` | 15 |
| `treasure_chests` | 15 |
| `tribal_totems` | 15 |
| `vending_dispenser` | 15 |
| `wasteland_storage` | 15 |
| `welding_workshop` | 15 |
| `wind_solar_rig` | 15 |
| `wizard_staves` | 15 |
| `arcade_coinop` | 14 |

## Run with 47 Kimi Agents

```bash
.venv-sand3d/bin/python tools/run_kimi_vivace_shards.py \
  --queue docs/metropolis-work-orders/mega_wishlist_queue.jsonl \
  run --concurrency 47 --model kimi-code/kimi-for-coding
```

## README & Benchmark Contract Audit

- **Schema & material contract:** `0` invalid `placement_class`, `0` invalid `mount_surface`, `0` non-ASCII IDs, `0` sub-14mm dimensions, `0` unapproved material presets, `0` missing `s3d.joint` mentions, and `0` overlaps across `master_queue.jsonl`, `out_sand3d_hf/`, `sand3d/programs/`, `sand3d/queue.json`, and `out_sand3d_mashup/`.

## Recommended Pincer Swarm (`kimi-code` 30x Pool)

```bash
.venv-sand3d/bin/python tools/run_kimi_vivace_shards.py \
  --queue docs/metropolis-work-orders/mega_wishlist_queue.jsonl \
  run --model kimi-code/kimi-for-coding --thinking low --concurrency 24

.venv-sand3d/bin/python tools/run_kimi_vivace_shards.py \
  --queue docs/metropolis-work-orders/mega_wishlist_queue.jsonl \
  run --model kimi-code/kimi-for-coding --thinking low --concurrency 23 --reverse
```
