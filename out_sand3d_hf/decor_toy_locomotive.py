"""Nostalgic chunky toy steam locomotive engine."""
import sand3d as s3d

BIRCH = ("birch", "#D9B582")
CRIMSON = ("glossy_plastic", "#C9342C")
BLUE = ("glossy_plastic", "#2A5DA8")
YELLOW = ("glossy_plastic", "#F0BE32")
EMERALD = ("glossy_plastic", "#2E7C4E")
CHARCOAL = ("painted_metal", "#2B2E33")


def build():
    # 4 thick crimson cylindrical wheels seated at z=0 (ry=90 centers Z at 0, so z=22 puts bottom at 0)
    with s3d.facets(10):
        w_fl = s3d.at(
            s3d.material(s3d.cylinder("wheel_front_left", 44, 18), *CRIMSON),
            x=-49,
            y=-58,
            z=22,
            ry=90,
        )
        w_fr = s3d.at(
            s3d.material(s3d.cylinder("wheel_front_right", 44, 18), *CRIMSON),
            x=31,
            y=-58,
            z=22,
            ry=90,
        )
        w_rl = s3d.at(
            s3d.material(s3d.cylinder("wheel_rear_left", 44, 18), *CRIMSON),
            x=-49,
            y=58,
            z=22,
            ry=90,
        )
        w_rr = s3d.at(
            s3d.material(s3d.cylinder("wheel_rear_right", 44, 18), *CRIMSON),
            x=31,
            y=58,
            z=22,
            ry=90,
        )

    # Birch chassis block (y=-94..+116, z=20..44)
    chassis = s3d.at(
        s3d.material(s3d.box("chassis_block", 68, 210, 24), *BIRCH),
        y=11,
        z=20,
    )

    # Wedge cowcatcher nose at -Y front (y=-124..-94)
    cowcatcher = s3d.at(
        s3d.material(s3d.wedge("cowcatcher_nose", 68, 30, 32, top=0), *CRIMSON),
        y=-109,
        z=12,
        rz=180,
    )

    # Royal-blue horizontal boiler cylinder (y=-94..+34, z=43..107)
    with s3d.facets(10):
        boiler = s3d.at(
            s3d.material(s3d.cylinder("boiler_cylinder", 64, 128), *BLUE),
            y=34,
            z=75,
            rx=90,
        )

    with s3d.facets(8):
        # Yellow flared smokestack (z=100..134)
        smokestack = s3d.at(
            s3d.material(s3d.cone("smokestack", 24, 34, d2=36), *YELLOW),
            y=-64,
            z=100,
        )

        # Steam dome (z=102..120)
        dome = s3d.at(
            s3d.material(s3d.dome("steam_dome", 32, 18), *YELLOW),
            y=-16,
            z=102,
        )

    # Open-windowed emerald cab at +Y rear (y=34..116, z=44..130)
    cab_front = s3d.at(
        s3d.material(s3d.box("cab_front_wall", 76, 12, 74), *EMERALD),
        y=38,
        z=44,
    )
    cab_back = s3d.at(
        s3d.material(s3d.box("cab_back_wall", 76, 12, 74), *EMERALD),
        y=108,
        z=44,
    )
    cab_sill_l = s3d.at(
        s3d.material(s3d.box("cab_side_sill_l", 12, 58, 30), *EMERALD),
        x=-32,
        y=73,
        z=44,
    )
    cab_sill_r = s3d.at(
        s3d.material(s3d.box("cab_side_sill_r", 12, 58, 30), *EMERALD),
        x=32,
        y=73,
        z=44,
    )
    cab_post_l = s3d.at(
        s3d.material(s3d.box("cab_post_l", 12, 12, 44), *EMERALD),
        x=-32,
        y=73,
        z=74,
    )
    cab_post_r = s3d.at(
        s3d.material(s3d.box("cab_post_r", 12, 12, 44), *EMERALD),
        x=32,
        y=73,
        z=74,
    )
    cab_roof = s3d.at(
        s3d.material(s3d.box("cab_roof", 86, 86, 12), *CHARCOAL),
        y=73,
        z=118,
    )

    return s3d.assembly(
        "decor_toy_locomotive",
        w_fl,
        w_fr,
        w_rl,
        w_rr,
        chassis,
        cowcatcher,
        boiler,
        smokestack,
        dome,
        cab_front,
        cab_back,
        cab_sill_l,
        cab_sill_r,
        cab_post_l,
        cab_post_r,
        cab_roof,
    )
