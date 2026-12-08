"""Trinidad chrome steelpan tenor drum on tripod stand seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
STEEL = ("steel", "#22252A")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        for i, (sx, sy) in enumerate(((1, 0), (-1, 0), (0, 1))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 28, 720), *STEEL), x=sx * 220, y=sy * 220, z=14))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_{i}", 48, 14), *RUBBER), x=sx * 220, y=sy * 220, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_post", 48, 780), *STEEL), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_collar", 120, 40), *STEEL), z=760))
        parts.append(s3d.at(s3d.material(s3d.cone("pan_dish", 680, 120, d2=220), *CHROME), z=790))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pan_rim", 680, 24), *CHROME), z=910))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_0", 24, 220), *STEEL), x=180, y=-120, z=880, ry=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("mallet_head_0", 48), *RUBBER), x=260, y=-120, z=1060))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mallet_1", 24, 220), *STEEL), x=-180, y=-120, z=880, ry=-24))
        parts.append(s3d.at(s3d.material(s3d.sphere("mallet_head_1", 48), *RUBBER), x=-260, y=-120, z=1060))
    return s3d.assembly("wf_carnival_steelpan_drum_stand", *parts)
