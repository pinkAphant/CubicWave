"""c12_skate_rail_flat_down_flat_3x6: terraced concrete deck with double-kink square grind rail."""
import sand3d as s3d

CONCRETE = ("concrete", "#d6d2c6")
STEEL = ("steel", "#383e46")


def build():
    upper_deck = s3d.material(
        s3d.at(s3d.box("upper_deck", 3000, 1800, 1500), y=2100, z=0), *CONCRETE)
    lower_flat = s3d.material(
        s3d.at(s3d.box("lower_flat", 3000, 1400, 200), y=-2300, z=0), *CONCRETE)
    bank = s3d.material(
        s3d.at(s3d.box("bank_slab", 2984, 3135, 200), y=-173, z=655, rx=24.5), *CONCRETE)

    rail_top = s3d.material(
        s3d.at(s3d.box("rail_flat_top", 60, 1747, 60), y=2100, z=1890), *STEEL)
    rail_slope = s3d.material(
        s3d.at(s3d.box("rail_slope", 52, 3148, 60), y=-173, z=1228, rx=25), *STEEL)
    rail_bot = s3d.material(
        s3d.at(s3d.box("rail_flat_bottom", 60, 1400, 60), y=-2300, z=560), *STEEL)

    posts = []
    for i, (py, pz, ph) in enumerate([
            (2700, 1490, 400), (1500, 1490, 400), (400, 1126, 365),
            (-900, 534, 351), (-2300, 190, 372)]):
        posts.append(s3d.material(
            s3d.at(s3d.box(f"rail_post_flange_{i}", 120, 120, 16), y=py, z=pz), *STEEL))
        posts.append(s3d.material(
            s3d.at(s3d.box(f"rail_post_{i}", 46, 46, ph), y=py, z=pz + 8), *STEEL))

    return s3d.assembly(
        "c12_skate_rail_flat_down_flat_3x6",
        upper_deck, lower_flat, bank, rail_top, rail_slope, rail_bot, *posts)
