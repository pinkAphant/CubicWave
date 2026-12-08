"""Canvas-sail 6-arm Cretan desert windmill with timber A-frame tower."""
import sand3d as s3d

PINE = ("pine", "#8A6C48")
OAK = ("oak", "#7A5836")
CANVAS = ("fabric", "#CFC4AE")
IRON = ("steel", "#3A3E44")

W, D, H = 1750, 1450, 2750


def build():
    parts = []
    # Timber A-frame tower legs (4 corner posts)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_leg_{sx}_{sy}", 90, 90, 1950), *PINE), x=sx * 420, y=sy * 420, z=0))
    # Cross braces
    parts.append(s3d.at(s3d.material(s3d.box("brace_front", 840, 60, 60), *PINE), y=-420, z=950))
    parts.append(s3d.at(s3d.material(s3d.box("brace_back", 840, 60, 60), *PINE), y=420, z=950))
    parts.append(s3d.at(s3d.material(s3d.box("brace_left", 60, 840, 60), *PINE), x=-420, z=950))
    parts.append(s3d.at(s3d.material(s3d.box("brace_right", 60, 840, 60), *PINE), x=420, z=950))
    # Top platform & bearing head
    parts.append(s3d.at(s3d.material(s3d.box("top_platform", 960, 960, 70), *PINE), z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("windmill_head", 320, 420, 260), *OAK), y=-80, z=1950))
    # Rear tail boom & stabilizer fin
    parts.append(s3d.at(s3d.material(s3d.box("tail_boom", 60, 620, 60), *PINE), y=520, z=2060))
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 30, 420, 480), *CANVAS), y=680, z=1880))

    with s3d.facets(10):
        # 6-spoke oak wheel with triangular canvas jib sails
        hub = s3d.at(s3d.material(s3d.cylinder("rotor_hub", 180, 140), *OAK), y=-280, z=2080, rx=90)
        parts.append(hub)
        for i in range(6):
            ang = i * 60
            spoke = s3d.at(s3d.material(s3d.box(f"spoke_{i}", 44, 44, 620), *OAK), y=-350, z=2080, ry=ang)
            sail = s3d.at(s3d.material(s3d.box(f"jib_sail_{i}", 260, 24, 420), *CANVAS), y=-365, z=2080, ry=ang)
            parts.extend([spoke, sail])

    return s3d.assembly("wind_solar_desert_sail_rotor", *parts)
