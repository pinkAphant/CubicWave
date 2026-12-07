"""Garden folk-art mini-windmill on a stone plinth with tapered oak tower, brass hub, and four watermelon-slice rotor blades."""
import sand3d as s3d

ROCK = ("rock", "#6B7075")
OAK = ("oak", "#9A6B3F")
BRASS = ("brass", "#D8A84E")
RIND_DARK = ("painted_metal", "#1F5E2E")
FLESH_RED = ("painted_metal", "#E83B4E")


def build():
    parts = []
    plinth = s3d.at(s3d.material(s3d.box("windmill_stone_plinth", 360, 360, 100), *ROCK), z=0)
    parts.append(plinth)

    with s3d.facets(8):
        tower = s3d.at(s3d.material(s3d.cone("oak_windmill_tower", 260, 920, d2=140), *OAK), z=100)
        cap = s3d.at(s3d.material(s3d.cone("tower_brass_cap", 164, 80, d2=32), *BRASS), z=1020)
        parts.extend([tower, cap])

    nacelle = s3d.at(s3d.material(s3d.box("rotor_nacelle", 130, 220, 120), *RIND_DARK), y=0, z=892)
    tail_vane = s3d.at(s3d.material(s3d.box("tail_vane_blade", 16, 220, 140), *FLESH_RED), y=220, z=900)
    parts.extend([nacelle, tail_vane])

    with s3d.facets(12):
        hub = s3d.at(s3d.material(s3d.cylinder("rotor_brass_hub", 96, 80), *BRASS), y=-110, z=960, rx=90)
        parts.append(hub)

    spar_v = s3d.at(s3d.material(s3d.box("blade_spar_vertical", 24, 24, 760), *OAK), x=0, y=-160, z=580)
    spar_h = s3d.at(s3d.material(s3d.box("blade_spar_horizontal", 760, 24, 24), *OAK), x=0, y=-160, z=948)
    parts.extend([spar_v, spar_h])

    blade_offsets = [
        (0, 210, 0, 146),
        (0, -210, 0, -146),
        (-210, 0, 90, 0),
        (210, 0, 90, 0),
    ]
    for i, (bx, bz, rot_y, trim_dz) in enumerate(blade_offsets):
        slat_y = -174 if i < 2 else -180
        slat = s3d.at(s3d.material(s3d.box(f"melon_blade_slat_{i}", 110, 16, 240), *FLESH_RED), x=bx, y=slat_y, z=840 + bz if rot_y == 0 else 960, ry=rot_y)
        if rot_y == 0:
            rim = s3d.at(s3d.material(s3d.box(f"blade_rind_trim_{i}", 120, 24, 32), *RIND_DARK), x=bx, y=slat_y - 4, z=944 + bz + trim_dz)
        else:
            rim_x = bx - 136 if bx < 0 else bx + 136
            rim = s3d.at(s3d.material(s3d.box(f"blade_rind_trim_{i}", 32, 24, 120), *RIND_DARK), x=rim_x, y=slat_y - 4, z=900)
        parts.extend([slat, rim])

    return s3d.assembly("wml_windmill_ornament", *parts)
