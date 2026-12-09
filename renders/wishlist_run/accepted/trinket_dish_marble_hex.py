"""Hexagonal marble trinket dish with recessed basin and copper beveled rim."""
import sand3d as s3d

MARBLE = ("marble", "#E2E6EC")
COPPER = ("copper", "#C87A54")


def build():
    with s3d.facets(6):
        # Marble body with recessed shallow basin (hollowed via cut)
        body_outer = s3d.extrude("marble_body", s3d.polygon(6, 128), 22)
        basin_cut = s3d.at(s3d.extrude("basin_tool", s3d.polygon(6, 96), 14), z=10)
        body = s3d.at(s3d.material(s3d.cut(body_outer, basin_cut), *MARBLE), z=0)

        # Copper beveled rim ring seated on top of body
        rim_outer = s3d.extrude("copper_rim", s3d.polygon(6, 128), 10)
        rim_hole = s3d.at(s3d.extrude("rim_hole_tool", s3d.polygon(6, 104), 12), z=-1)
        rim = s3d.at(s3d.material(s3d.cut(rim_outer, rim_hole), *COPPER), z=16)

    return s3d.assembly("trinket_dish_marble_hex", body, rim)
