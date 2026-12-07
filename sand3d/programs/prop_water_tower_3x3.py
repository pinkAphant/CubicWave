"""prop_water_tower_3x3 — 3000 x 3000 x 6000 rooftop/skatepark wooden barrel water tower."""
import sand3d as s3d

W, D, H = 3000, 3000, 6000
STEEL = ("steel", "#4b5563")
WOOD = ("oak", "#925e36")
ROOF = ("painted_metal", "#52525b")

PIECE_META = {"no_collider": ["hoop_0"]}


def build():
    # 4 corner steel stilts + cross-braces + deck platform up to z = 3100 mm
    legs = [
        s3d.at(s3d.box(f"leg_{i}", 150, 150, 3050), x=lx, y=ly, z=0)
        for i, (lx, ly) in enumerate(((-1050, -1050), (1050, -1050), (-1050, 1050), (1050, 1050)))
    ]
    girts = [
        s3d.at(s3d.box(f"girt_x_{z}", 2100, 90, 90), x=0, y=sy, z=z)
        for z in (1200, 2300) for sy in (-1050, 1050)
    ] + [
        s3d.at(s3d.box(f"girt_y_{z}", 90, 2100, 90), x=sx, y=0, z=z)
        for z in (1200, 2300) for sx in (-1050, 1050)
    ]
    deck = s3d.at(s3d.box("platform_deck", W, D, 120), x=0, y=0, z=3050)
    steel_frame = s3d.material(s3d.join(deck, *legs, *girts), *STEEL)

    # 12-gon wooden stave barrel (diameter 2500 mm, z = 3170..5320)
    barrel = s3d.material(s3d.at(s3d.extrude("barrel", s3d.polygon(12, 2500), 2150), z=3170), *WOOD)
    hoops = s3d.material(
        s3d.join(*[s3d.at(s3d.extrude(f"hoop_{i}", s3d.polygon(12, 2560), 60), z=3400 + i * 520) for i in range(4)]),
        *STEEL,
    )
    # Conical 12-gon stepped roof cap reaching z = 6000 mm
    cap_lo = s3d.at(s3d.extrude("cap_lo", s3d.polygon(12, 2760), 340), z=5320)
    cap_hi = s3d.at(s3d.extrude("cap_hi", s3d.polygon(12, 1300), 340), z=5660)
    roof = s3d.material(s3d.join(cap_lo, cap_hi), *ROOF)
    return s3d.group("prop_water_tower", steel_frame, barrel, hoops, roof)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_water_tower_3x3.glb")
