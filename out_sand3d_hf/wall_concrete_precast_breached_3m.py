"""wall_concrete_precast_breached_3m — 3000x740x2600 mm smashed C12 precast perimeter wall.

Intact end piers at x=+-1330 and jagged broken concrete wall shards framing a real open
1600 mm demolition pass-through, rimmed with bent rusted steel rebar rods and a chunky
connected pile of faceted concrete rubble blocks resting at the base.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#8b8e92")
REBAR = ("steel", "#7a4630")
RUBBLE = ("rock", "#7f8286")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "pier_west",
    "mass_kg": {"pier_west": 900.0},
    "root_extras": {"propRole": "compound_wall_breached", "socketType": "wall", "contactDots": []},
}

# jagged inner edge, bottom edge at x=-800 leaving the 1600 mm breach
SHARD_PTS = [(-1160, 0), (-800, 0), (-840, 300), (-790, 650), (-850, 1000),
             (-800, 1350), (-860, 1700), (-810, 2000), (-870, 2250), (-1160, 2350)]


def shard(name, pts):
    ext = s3d.extrude(name, s3d.poly(pts), 340)
    return s3d.material(s3d.at(ext, rx=90, y=170, z=0), *CONCRETE)


def rod(name, x, y, z, h, rx=0, ry=0):
    with s3d.facets(8):
        r = s3d.cylinder(name, 16, h)
    return s3d.material(s3d.at(r, x=x, y=y, z=z, rx=rx, ry=ry), *REBAR)


def build():
    parts = []
    for name, xc in (("pier_west", -1330), ("pier_east", 1330)):
        parts.append(s3d.material(s3d.at(s3d.box(name, 340, 340, 2600), x=xc, z=0), *CONCRETE))

    west = shard("shard_west", SHARD_PTS)
    parts.append(west)
    east_pts = [(-x, z) for x, z in reversed(SHARD_PTS)]
    parts.append(shard("shard_east", east_pts))

    # bent rebar protruding from the broken shard edges into the breach
    parts.append(rod("rebar_w1", -850, -90, 440, 300, ry=55))
    parts.append(rod("rebar_w2", -850, 60, 820, 300, ry=40))
    parts.append(rod("rebar_w3", -850, -40, 1220, 300, ry=65))
    parts.append(rod("rebar_w4", -850, 80, 1670, 300, ry=45))
    parts.append(rod("rebar_e1", 850, 70, 460, 300, ry=-50))
    parts.append(rod("rebar_e2", 850, -60, 880, 300, ry=-40))
    parts.append(rod("rebar_e3", 850, 30, 1380, 300, ry=-60))
    parts.append(rod("rebar_e4", 850, -70, 1720, 300, ry=-45))

    # connected rubble pile in the breach (butt-jointed footprints, no coplanar overlap)
    chunks = (
        ("rubble_a", 300, 260, 160, -650, 0, 0),
        ("rubble_b", 260, 300, 200, -370, 60, 0),
        ("rubble_c", 240, 220, 180, -120, -60, 0),
        ("rubble_d", 280, 200, 140, 140, 20, 0),
        ("rubble_e", 260, 300, 190, 410, 0, 0),
        ("rubble_f", 260, 280, 170, 670, 10, 0),
        ("rubble_g", 200, 200, 130, -230, -270, 0),
        ("rubble_h", 260, 240, 140, 410, 250, 190),
        ("rubble_k", 170, 150, 110, 60, 40, 150),
    )
    for name, w, d, h, xc, yc, zc in chunks:
        rz = 25 if name == "rubble_k" else 0
        parts.append(s3d.material(s3d.at(s3d.box(name, w, d, h), x=xc, y=yc, z=zc, rz=rz), *RUBBLE))
    with s3d.facets(6):
        for name, dd, xc, yc, zc in (("rubble_i", 200, -100, -20, 130),
                                     ("rubble_j", 170, 290, 0, 120),
                                     ("rubble_l", 150, -420, 80, 160)):
            parts.append(s3d.material(s3d.at(s3d.sphere(name, dd), x=xc, y=yc, z=zc), *RUBBLE))

    # two rebar stubs sticking up out of the rubble
    parts.append(rod("rebar_r1", -150, 20, 150, 320, rx=12))
    parts.append(rod("rebar_r2", 330, -30, 160, 300, rx=-15))

    return s3d.assembly("wall_concrete_precast_breached_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/wall_concrete_precast_breached_3m.glb")
