"""Agua fresca vitrolero beverage table with three glass barrel jars."""
import sand3d as s3d

PINE = ("pine", "#C49B63")
GLASS = ("glass", "#E2F4F8")
MILK = ("foam", "#F4EFE6")
HIBISCUS = ("foam", "#B8244A")
LIME = ("foam", "#8CC63F")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Folding pine table (1100 x 640 x 760)
    for sx in (-490, 490):
        for sy in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 720), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 1100, 640, 40), *PINE), z=720))

    # Three large glass barrel jars filled with milky, hibiscus, and lime drinks
    jar_specs = [
        (-340, MILK, "milky"),
        (0, HIBISCUS, "hibiscus"),
        (340, LIME, "lime"),
    ]
    with s3d.facets(12):
        for jx, mat, name in jar_specs:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_{name}", 220, 340), *GLASS), x=jx, z=760))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drink_{name}", 200, 260), *mat), x=jx, z=760))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lid_{name}", 230, 24), *STEEL), x=jx, z=1100))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tap_{name}", 24, 60), *STEEL), x=jx, y=-120, z=820, rx=90))

    return s3d.assembly("wf_ddlm_horchata_vitrolero_stand", *parts)
