"""Coal Seam Mine Boulder 1080x980x860 mm seated at z=0: layered rock mine rock
intersected by glossy jet-black anthracite coal veins (s3d.facets(6))."""
import sand3d as s3d

ROCK = ("rock", "#686C70")
COAL = ("rock", "#1C1E22")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.material(s3d.cone("mine_base", 1080, 320, 760), *ROCK))
        parts.append(s3d.at(s3d.material(s3d.dome("mine_crown", 720, 540), *ROCK), z=320))
        parts.append(s3d.at(s3d.material(s3d.cone("coal_vein_a", 340, 620, 60), *COAL),
                            x=-220, y=-120, z=180, ry=-24))
        parts.append(s3d.at(s3d.material(s3d.cone("coal_vein_b", 300, 560, 60), *COAL),
                            x=240, y=80, z=200, ry=26))
        parts.append(s3d.at(s3d.material(s3d.cone("coal_vein_c", 260, 480, 50), *COAL),
                            x=40, y=220, z=260, rx=22))
    return s3d.assembly("crystal_node_coal_seam", *parts)
