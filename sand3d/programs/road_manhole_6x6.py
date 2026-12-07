"""road_manhole_6x6 — 6000 x 6000 x 100 crowned asphalt street with flush cast-iron manhole."""
import sand3d as s3d

W, D, H = 6000, 6000, 100
DECK, CROWN = 57, 40
FLAT = 600
PAINT = 3
DASH, GAP = 800, 500
ASPHALT = ("concrete", "#1f2124", 0.9)
LANE = ("plastic", "#f2f2ec", 0.55)
IRON = ("steel", "#454c54")

PIECE_META = {"no_collider": [f"lane_dash_{i + 1}" for i in range(4)] + ["manhole_cover", "manhole_ring"]}


def build():
    deck = s3d.material(s3d.box("asphalt_deck", W, D, DECK), *ASPHALT)
    crown = s3d.material(s3d.at(s3d.wedge("crown", 5800, D, CROWN, FLAT), z=DECK), *ASPHALT)
    deck = s3d.join(deck, crown)

    dashes = [
        s3d.material(s3d.at(s3d.box(f"lane_dash_{i + 1}", 150, DASH, PAINT), x=0, y=-1950 + i * (DASH + GAP), z=DECK + CROWN), *LANE)
        for i in range(4)
    ]

    # Flush cast-iron manhole ring & 12-gon waffle lid offset in right lane (x=1350, y=-450)
    ring = s3d.material(s3d.at(s3d.extrude("manhole_ring", s3d.polygon(12, 820), 14), x=1350, y=-450, z=70), *IRON)
    lid = s3d.material(s3d.at(s3d.extrude("manhole_cover", s3d.polygon(12, 700), 18), x=1350, y=-450, z=72), *IRON)
    return s3d.group("road_manhole", deck, *dashes, ring, lid)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/R_Manhole_6x6.glb")
