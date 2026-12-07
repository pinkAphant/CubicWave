"""Asphalt-to-cobble road transition apron with granite divider header."""
import sand3d as s3d

ASPHALT = ("concrete", "#1f2124")
GRANITE = ("rock", "#949088")
MORTAR = ("concrete", "#585754")
COBBLE = ("rock", "#706d67")
COBBLE_ALT = ("rock", "#615e59")
PIECE_META = {"colliderMode": "trimesh"}

ASPHALT_SECTION = [(-3000, 0), (3000, 0), (3000, 90), (0, 100), (-3000, 90)]


def build():
    asphalt = s3d.at(s3d.extrude("crowned_asphalt", s3d.poly(ASPHALT_SECTION), 1400),
                     rx=90, y=-100)
    parts = [s3d.material(asphalt, *ASPHALT),
             s3d.material(
                 s3d.at(s3d.box("granite_divider", 6000, 200, 100), z=0), *GRANITE),
             s3d.material(
                 s3d.at(s3d.box("cobble_mortar_bed", 6000, 1400, 80), y=800, z=0),
                 *MORTAR)]
    for i in range(6):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"cobble_course_{i}", 6000, 216, 20),
                   y=208 + i * 232, z=80),
            *(COBBLE if i % 2 else COBBLE_ALT)))
    return s3d.assembly("c12_cobble_road_asphalt_trans_6x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_road_asphalt_trans_6x3.glb")
