"""Carved octagonal marble executive ashtray with recessed basin and brass rests."""
import sand3d as s3d

MARBLE = ("marble", "#e4e0d8")
BRASS = ("brass", "#d8a84e")


def build():
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.cylinder("marble_body", 148, 44), *MARBLE), z=0)
        basin = s3d.at(s3d.cylinder("basin_cavity", 116, 28), z=16)
        body = s3d.cut(body, basin)

    rests = []
    with s3d.facets(6):
        for i, (rx, ry) in enumerate(((36, 0), (-36, 0), (0, 36), (0, -36))):
            rest = s3d.at(s3d.material(s3d.cylinder(f"brass_rest_{i}", 18, 10), *BRASS), x=rx, y=ry, z=16)
            rests.append(rest)

    return s3d.assembly("ashtray_octagonal_marble", body, *rests)
