"""Classic heavy round glass diner ashtray with four perimeter cigarette notches."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("ashtray_base", 124, 12), *GLASS), z=0)
        rim = s3d.at(s3d.material(s3d.tube("ashtray_rim", 124, 96, 26), *GLASS), z=12)
    # Four perimeter cigarette notches cut into the rim
    notches = []
    for i, (nx, ny) in enumerate([(62, 0), (-62, 0), (0, 62), (0, -62)]):
        notch = s3d.at(s3d.box(f"notch_cut_{i}", 24, 24, 24), x=nx, y=ny, z=20)
        notches.append(notch)
    rim = s3d.cut(rim, *notches)

    return s3d.assembly("ashtray_round_glass", base, rim)
