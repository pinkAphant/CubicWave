"""Flared cul-de-sac throat with crowned cobble bed and curved curb cheeks."""
import sand3d as s3d

COBBLE = ("rock", "#706d67")
COBBLE_ALT = ("rock", "#615e59")
GRANITE = ("rock", "#949088")
PIECE_META = {"colliderMode": "trimesh"}

BED = [(-3000, 0), (3000, 0), (3000, 86), (0, 96), (-3000, 86)]
CHEEK = [(2996, 1500), (2996, -500), (2896, -200), (2746, 300),
         (2666, 800), (2650, 1500)]


def build():
    bed = s3d.at(s3d.extrude("crowned_cobble_bed", s3d.poly(BED), 3000), rx=90, y=1500)
    parts = [s3d.material(bed, *COBBLE)]
    for i in range(6):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"cobble_course_{i}", 5280, 460, 12),
                   y=-1250 + i * 500, z=88),
            *(COBBLE if i % 2 else COBBLE_ALT)))
    cheek = s3d.extrude("curb_cheek_east", s3d.poly(CHEEK), 150)
    parts.append(s3d.material(cheek, *GRANITE))
    mirrored = [(-x, y) for x, y in reversed(CHEEK)]
    parts.append(s3d.material(
        s3d.extrude("curb_cheek_west", s3d.poly(mirrored), 150), *GRANITE))
    return s3d.assembly("c12_cobble_culdesac_neck_6x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_culdesac_neck_6x3.glb")
