"""Vice City 4-way intersection: 6000 x 6000 flat deck, 4 stop lines, manhole.

Right-hand traffic: each approach's stop line spans only its entering lane
(2800 x 500 mm), set back 1750 mm from the centre. A cast-iron manhole sits at
the crossing's middle — a 40 mm rim ring with the 680 mm cover recessed 1 mm
below the rim top. Deck tops at 97 mm; every painted detail reaches exactly
the 100 mm tile height.
"""
import sand3d as s3d

W, D, H = 6000, 6000, 100
DECK, PAINT = 97, 3
LINE_L, LINE_W = 2800, 500          # stop line: 2800 across the entering lane
SETBACK = 2000                      # stop line centre, from the intersection centre
ASPHALT = ("concrete", "#1f2124", 0.9)
LANE = ("plastic", "#f2f2ec", 0.55)
IRON = ("painted_metal", "#3a3d42", 0.55, 0.75)


def build():
    deck = s3d.material(s3d.box("asphalt_deck", W, D, DECK), *ASPHALT)
    # entering lanes: heading +Y keeps right (+X); -Y -> -X; -X -> +Y; +X -> -Y
    south = s3d.material(s3d.box("stop_line_south", LINE_L, LINE_W, PAINT), *LANE)
    north = s3d.material(s3d.box("stop_line_north", LINE_L, LINE_W, PAINT), *LANE)
    east = s3d.material(s3d.box("stop_line_east", LINE_W, LINE_L, PAINT), *LANE)
    west = s3d.material(s3d.box("stop_line_west", LINE_W, LINE_L, PAINT), *LANE)
    lines = [s3d.at(south, x=1500, y=-SETBACK, z=DECK),
             s3d.at(north, x=-1500, y=SETBACK, z=DECK),
             s3d.at(east, x=SETBACK, y=1500, z=DECK),
             s3d.at(west, x=-SETBACK, y=-1500, z=DECK)]
    rim = s3d.material(s3d.at(s3d.tube("manhole_rim", 760, 680, 6), x=0, y=0, z=DECK - 3), *IRON)
    cover = s3d.material(s3d.at(s3d.cylinder("manhole_cover", 680, 4), x=0, y=0, z=DECK - 2), *IRON)
    return s3d.group("road_intersect", deck, *lines, rim, cover)


PIECE_META = {"no_collider": ["stop_line_south", "stop_line_north", "stop_line_east",
                              "stop_line_west", "manhole_rim", "manhole_cover"]}


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/R_Intersection_6x6.glb")
