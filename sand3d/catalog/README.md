# Sand3D world catalog

Everyday world props for the future-retro city, in the prompt shape the v6 model was trained on.
Mechanical parts, gears, cranks, vehicles, guns and swords stay out: the mega wishlist and Kolmo CAD cover those.

`world_catalog_v1_b01.jsonl` is batch 1: **3,000 items**, 679 of them with named joints, 30 of them C12 wall
panels (3 m grid). Every id is new against everything CubicWave already has (work-order queues, `sand3d/queue.json`,
`sand3d/programs`, `out_sand3d*`, the unmade wishlist).

| place | category | id prefix | items | with joints |
|---|---|---|---:|---:|
| bakery | bakery | `bake_` | 60 | 11 |
| bathroom | bathroom | `bath_` | 150 | 46 |
| bookstore | bookstore | `book_` | 120 | 12 |
| car_interior | car_trinkets | `car_` | 120 | 9 |
| city_street | city_street | `city_` | 160 | 39 |
| clothing_store | clothing_store | `cloth_` | 140 | 19 |
| deli | deli | `deli_` | 120 | 23 |
| earring_store | earring_store | `ear_` | 50 | 13 |
| electronics_store | electronics | `elec_` | 140 | 42 |
| flower_shop | flower_shop | `flor_` | 45 | 7 |
| gas_station | gs_auto_shelf | `gs_` | 45 | 3 |
| gas_station | gs_candy | `gs_` | 100 | 10 |
| gas_station | gs_canned | `gs_` | 50 | 2 |
| gas_station | gs_chips | `gs_` | 60 | 3 |
| gas_station | gs_dairy | `gs_` | 45 | 3 |
| gas_station | gs_drinks | `gs_` | 70 | 9 |
| gas_station | gs_fixtures | `gs_` | 60 | 15 |
| gas_station | gs_forecourt | `gs_` | 35 | 6 |
| gas_station | gs_hot_food | `gs_` | 45 | 17 |
| gas_station | gs_household_shelf | `gs_` | 45 | 5 |
| grocery | grocery_produce | `groc_` | 100 | 12 |
| hardware_store | hardware_store | `hw_` | 80 | 21 |
| house | home_everyday | `home_` | 130 | 23 |
| house | house_openings | `open_` | 150 | 121 |
| jewelry_store | jewelry_store | `jewel_` | 80 | 32 |
| mmo_village | mmo_village | `vill_` | 120 | 20 |
| money | money | `money_` | 120 | 21 |
| music_store | music_store | `mus_` | 50 | 13 |
| necklace_store | necklace_store | `neck_` | 50 | 15 |
| pharmacy | pharmacy | `rx_` | 60 | 13 |
| road_trip | road_trip | `trip_` | 160 | 37 |
| slice_of_life_town | jp_town | `town_` | 100 | 24 |
| toy_store | toy_store | `toy_` | 80 | 14 |
| watch_store | watch_store | `watch_` | 60 | 19 |

## Run it on the 4070 Super PC

1. Start llama-server with the v6 GGUF the usual way (v6 card), listening on `http://127.0.0.1:8080`.
2. From the CubicWave folder, on this branch:

```powershell
python tools\run_wishlist.py --server http://127.0.0.1:8080 --queue sand3d\catalog\world_catalog_v1_b01.jsonl --spec sft --out renders\world_catalog_run
```

- `--spec sft` sends each row exactly the way the v6 SFT rows were written: `kolmogorov_mini3d.format_user_spec`
  with the row's `prompt` as the Brief, sorted target extents, the joint list and the triangle budget, under the
  same system prompt. Without it the script keeps its older RLVR layout, which is not the layout the SFT rows used.
- It is resumable: stop it any time and run the same command again; ids already in `results.jsonl` are skipped.
- `--limit 50` runs a first slice. The order is a seeded shuffle, so any slice is a fair sample of all places.
- The tokenizer defaults to `D:\AI\models\Qwen4-35B-A3B` (`--tokenizer` to change it).

Output in `renders\world_catalog_run\`: `results.jsonl` (reward, breakdown, reasons and completion for every item)
and `accepted\<id>.py` for rewards of 0.85 and up. Per `AGENTS.md`, an accepted program counts as a piece only after
`sand3d\build_and_check.py --only <id>` exits 0; the green ones are the v7 SFT candidates.

## Row format

```json
{"id": "gs_milk_carton_gable_half_gallon", "category": "gs_dairy", "place": "gas_station", "style": "future_retro",
 "batch": "world_v1_b01", "placement_class": "metric", "room_roles": ["cooler_aisle"], "mount_surface": "shelf",
 "dims_mm": [95, 95, 248], "joints": [], "tri_budget": 520, "tier": "7b-auto",
 "dims_source": "US half-gallon gable-top carton", "prompt": "Metric 95x95x248 mm ..."}
```

- `dims_mm` is W x D x H in mm, every side at least 10 mm, because the model and reward treat anything thinner as a
  wafer. Items that are thinner in real life (bills, coins, cards, card-stock air fresheners, outlet plates,
  magazines) carry `real_dims_mm`, so the engine can scale the built GLB down to the real size on import.
- `prompt` starts with `Metric WxDxH mm` (or `C12 3000x200x3000 mm` for C12 panels), names every part with a
  preset material and a hex colour, names each joint as `s3d.joint('<name>', ...)`, and ends with the `s3d.facets`
  and z=0 sentence, the same style as the mega wishlist briefs. Prose is positive only, since the reward penalises
  negative words.
- Openings (doors, windows, mirrors, cabinets) follow the v7 openings plan: cut through with 20 mm overshoot,
  panes set back 10 mm, 4 mm leaf air, one hinge line per leaf on its own jamb, centred on X = 0.
- `style` and `batch` are there for scale: a later batch can change look or source without touching these rows.

## Check rows before a run

```bash
python sand3d/catalog/validate_catalog.py sand3d/catalog/world_catalog_v1_b01.jsonl --repo .
```

It checks the schema, id shape and reuse against everything in the repo (including other catalog batches), dims
against the prompt, material presets and hex callouts, joint names in the prompt, prompt length, negative words,
real brand and game names, and near-duplicate prompts inside a category. Batch 1 reports `3000 rows, 0 problems`.

## Growing to 100,000

- Add batches as new files, `world_catalog_v1_b02.jsonl`, `..._b03.jsonl`, about 3,000 rows each; 34 batches
  reach 100,000. Keep `batch` matching the file name, and run the validator with `--repo .` so a new batch can
  never reuse an id from this one or from the older queues.
- New places get their own prefix and category; existing places grow by adding categories under the same prefix
  (for example more `gs_` shelves). Places still open: diner, laundromat, arcade, motel, school, office, hospital
  ward, train station, airport gate, harbour, beach, park, stadium, mall food court, pawn shop, barber, tattoo
  parlour, garage interior, farm, mine, castle market, skate park.
- A new look is a new `style` value (and a new `batch` series, `world_v2_*`), never edits to these rows.
- After each run, the green `accepted` programs become v7 SFT rows, so later batches are written against a model
  that already knows the earlier ones.
