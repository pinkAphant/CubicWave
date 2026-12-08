"""Industrial 950 mm bunker exhaust fan shroud unit."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
HOUSING = ("painted_metal", "#525860")
ALU = ("aluminium", "#A2A8AE")


def build():
    parts = []
    # Skid frame at z=0..60
    skid_l = s3d.at(s3d.material(s3d.box("skid_left", 60, 620, 60), *STEEL), x=-420, z=0)
    skid_r = s3d.at(s3d.material(s3d.box("skid_right", 60, 620, 60), *STEEL), x=420, z=0)
    parts.extend([skid_l, skid_r])

    # Flared cylindrical bell housing (hollowed)
    with s3d.facets(18):
        outer_bell = s3d.at(s3d.material(s3d.cylinder("bell_housing", 960, 1020), *HOUSING), z=60)
        inner_bore = s3d.at(s3d.cylinder("bell_bore", 860, 1040), z=50)
        bell = s3d.cut(outer_bell, inner_bore)
        parts.append(bell)

        # 6-blade axial impeller
        hub = s3d.at(s3d.material(s3d.cylinder("impeller_hub", 220, 260), *ALU), z=440)
        parts.append(hub)
        for i in range(6):
            blade = s3d.at(
                s3d.material(s3d.box(f"impeller_blade_{i}", 320, 24, 220), *ALU),
                x=280,
                z=460,
                rz=i * 60,
            )
            parts.append(blade)

    # Top protective grille bars
    for i in range(5):
        bar = s3d.at(
            s3d.material(s3d.box(f"top_grille_{i}", 880, 24, 24), *STEEL),
            y=-320 + i * 160,
            z=1080,
        )
        parts.append(bar)

    return s3d.assembly("airlock_cooling_fan_shroud", *parts)
