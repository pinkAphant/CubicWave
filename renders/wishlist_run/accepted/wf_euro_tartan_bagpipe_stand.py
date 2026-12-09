"""Highland great bagpipe on display stand seated at z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#B82020")
WALNUT = ("walnut", "#2A1A14")
IVORY = ("ceramic", "#F4EFE4")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        # Display stand base seated at z=0
        stand_base = s3d.at(s3d.material(s3d.cylinder("stand_base", 220, 24), *STEEL), x=0, y=0, z=0)
        stand_post = s3d.at(s3d.material(s3d.cylinder("stand_post", 36, 260), *STEEL), x=0, y=0, z=24)
        parts.extend([stand_base, stand_post])

        # Tartan-clad airbag
        bag = s3d.at(s3d.material(s3d.cylinder("tartan_bag", 220, 340), *FABRIC), x=0, y=0, z=280)
        parts.append(bag)

        # Blowpipe
        blowpipe = s3d.at(s3d.material(s3d.cylinder("blowpipe", 24, 220), *WALNUT), x=-120, y=0, z=420, ry=-20)
        parts.append(blowpipe)

        # Three drone pipes rising to z=1080
        for i, dx in enumerate((-60, 0, 60)):
            drone = s3d.at(s3d.material(s3d.cylinder(f"drone_pipe_{i}", 26, 560), *WALNUT), x=dx, y=0, z=520)
            ferrule = s3d.at(s3d.material(s3d.cylinder(f"drone_ferrule_{i}", 32, 24), *IVORY), x=dx, y=0, z=1056)
            parts.extend([drone, ferrule])

    return s3d.assembly("wf_euro_tartan_bagpipe_stand", *parts)
