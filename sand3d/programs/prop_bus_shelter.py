"""prop_bus_shelter — 3000 x 1500 x 2400 steel & glass Bus Stop shelter with bench and sign."""
import sand3d as s3d

W, D, H = 3000, 1500, 2400
STEEL = ("steel", "#4b5563")
GLASS = ("glass", "#93c5fd")
SIGN_BG = ("painted_metal", "#1e293b")
SIGN_FG = ("plastic", "#f8fafc")
WOOD = ("oak", "#a16207")
MAP_PAPER = ("plastic", "#e2e8f0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 240.0},
    "colliderMode": "box",
    "no_collider": ["sign_text", "map_poster"],
    "root_extras": {"propRole": "bus_shelter", "socketType": "sidewalk"},
}


def build():
    # 4 corner steel posts + rear horizontal rails + sloped roof canopy
    roof = s3d.at(s3d.box("body", W, D, 90), x=0, y=0, z=2110)
    posts = [
        s3d.at(s3d.box(f"post_{i}", 90, 90, 2120), x=px, y=py, z=0)
        for i, (px, py) in enumerate(((-1410, 680), (1410, 680), (-1410, -680), (1410, -680)))
    ]
    sign_box = s3d.at(s3d.box("sign_box", 1400, 140, 200), x=0, y=-600, z=2200)
    back_bar = s3d.at(s3d.box("back_bar", 2820, 60, 70), x=0, y=680, z=1050)
    side_box = s3d.at(s3d.box("ad_frame", 100, 960, 1400), x=-1410, y=0, z=450)
    body = s3d.material(s3d.join(roof, back_bar, side_box, *posts), *STEEL)

    sign_panel = s3d.material(sign_box, *SIGN_BG)
    letters = s3d.extrude("sign_text", s3d.text("BUS STOP", 130), 20)
    letters = s3d.at(letters, rx=90)
    letters = s3d.material(s3d.at(letters, x=0, y=-675, z=2235, anchor="-Y-Z"), *SIGN_FG)

    map_poster = s3d.material(s3d.at(s3d.box("map_poster", 110, 820, 1200), x=-1410, y=0, z=550), *MAP_PAPER)

    # Rear glass panes
    glass_back = s3d.material(s3d.at(s3d.box("glass_back", 2720, 20, 1920), x=0, y=680, z=160), *GLASS)
    glass_r = s3d.material(s3d.at(s3d.box("glass_right", 20, 1240, 1920), x=1410, y=0, z=160), *GLASS)

    # Built-in wooden slatted bench inside shelter
    bench_seat = s3d.material(s3d.at(s3d.box("bench_seat", 1800, 460, 55), x=200, y=380, z=430), *WOOD)
    bench_legs = s3d.material(
        s3d.join(
            s3d.at(s3d.box("leg_l", 70, 420, 430), x=-600, y=380, z=0),
            s3d.at(s3d.box("leg_r", 70, 420, 430), x=1000, y=380, z=0),
        ),
        *STEEL,
    )
    return s3d.assembly("prop_bus_shelter", body, sign_panel, letters, map_poster, glass_back, glass_r, bench_seat, bench_legs)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_bus_shelter.glb")
