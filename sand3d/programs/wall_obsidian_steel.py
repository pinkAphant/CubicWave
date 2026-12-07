"""wall_obsidian_steel — obsidian fortress steel panel wall with vermilion laser slit.

Envelope: 3000 x 220 x 3000 mm (X in [-1500, +1500], Y in [-120, +100], Z in [0, 3000]).
Chamfered upper/lower titanium plates flank a 240 mm mid-band armored visor channel
housing a recessed glowing vermilion energy laser slit (no_collider).
"""
import sand3d as s3d

CORE_METAL = ("painted_metal", "#1d232b")
PLATE_STEEL = ("steel", "#252c36")
CHANNEL_STEEL = ("steel", "#171c22")
LASER_RED = ("light", "#ff2233")

PIECE_META = {"no_collider": ["neon_slit"]}


def build():
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", 3000, 190, 3000), y=5), *CORE_METAL
    )

    plate_lo = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("plate_lo", 2600, 30, 1240), 6), y=-105, z=140),
        *PLATE_STEEL,
    )
    plate_hi = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("plate_hi", 2600, 30, 1240), 6), y=-105, z=1620),
        *PLATE_STEEL,
    )

    channel_l = s3d.material(
        s3d.at(s3d.box("channel_l", 200, 30, 3000), x=-1400, y=-105),
        *CHANNEL_STEEL,
    )
    channel_r = s3d.material(
        s3d.at(s3d.box("channel_r", 200, 30, 3000), x=+1400, y=-105),
        *CHANNEL_STEEL,
    )

    visor_rails = s3d.material(
        s3d.at(s3d.box("visor_rails", 2600, 16, 24), y=-98, z=1432),
        *CHANNEL_STEEL,
    )
    visor_rails = s3d.join(
        visor_rails,
        s3d.material(
            s3d.at(s3d.box("visor_rail_hi", 2600, 16, 24), y=-98, z=1544),
            *CHANNEL_STEEL,
        ),
    )

    neon_slit = s3d.material(
        s3d.at(s3d.box("neon_slit", 2600, 10, 60), y=-95, z=1470),
        *LASER_RED,
        emission=1.2,
    )

    return s3d.assembly(
        "wall_obsidian_steel",
        core_wall,
        plate_lo,
        plate_hi,
        channel_l,
        channel_r,
        visor_rails,
        neon_slit,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_obsidian_steel_3x3.glb")
