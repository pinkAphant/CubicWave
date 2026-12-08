"""Industrial gas pressure-relief valve manifold tree with three brass valves."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
BRASS = ("brass", "#C49A42")
RED = ("painted_metal", "#B82E26")


def build():
    parts = []
    # Steel floor header pipe at z=0..120
    with s3d.facets(16):
        header = s3d.at(s3d.material(s3d.cylinder("floor_header_pipe", 120, 620), *STEEL), x=-310, z=60, ry=90)
        parts.append(header)

    # Three upright brass spring-loaded relief valves
    for i, vx in enumerate((-180, 0, 180)):
        with s3d.facets(16):
            riser = s3d.at(s3d.material(s3d.cylinder(f"valve_riser_{i}", 48, 1080), *BRASS), x=vx, z=120)
            spring_body = s3d.at(s3d.material(s3d.cylinder(f"valve_spring_{i}", 76, 140), *BRASS), x=vx, z=1200)
            parts.extend([riser, spring_body])

        # Red test levers
        lever = s3d.at(s3d.material(s3d.box(f"test_lever_{i}", 110, 24, 24), *RED), x=vx + 45, z=1260)
        parts.append(lever)

    return s3d.assembly("airlock_pressure_relief_tree", *parts)
