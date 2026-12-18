"""11-note lotus steel tongue drum with braided rope rim and mallets (300x300x165 mm)."""
import sand3d as s3d

TEAL = ("painted_metal", "#2E6B62")
ROPE = ("fabric", "#C6935A")
BIRCH = ("birch", "#E8D2B0")


def build():
    with s3d.facets(12):
        shell = s3d.at(s3d.material(s3d.cylinder("drum_shell", 300, 110), *TEAL), z=0)
        dome = s3d.at(s3d.material(s3d.dome("drum_dome", 300, 55), *TEAL), z=110)
        rope = s3d.at(s3d.material(s3d.torus("rope_rim", 292, 16), *ROPE), z=102)
    parts = [shell, dome, rope]
    for i, (mx, my) in enumerate(((-40, -20), (40, 20))):
        with s3d.facets(6):
            shaft = s3d.at(s3d.material(s3d.cylinder(f"mallet_shaft_{i}", 14, 120), *BIRCH), x=mx, y=my, z=152, ry=90)
            head = s3d.at(s3d.material(s3d.sphere(f"mallet_head_{i}", 26), *BIRCH), x=mx + 120, y=my, z=139)
        parts += [shaft, head]
    return s3d.assembly("hobby_steel_tongue_drum", *parts)
