"""Copper Alembic Still 680x480x920 mm: steel tripod burner stand, glowing flame,
bulbous copper boiler, swan-neck condenser tube, glass receiving flask."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
COPPER = ("copper", "#C8723A")
FLAME = ("light", "#FF7822")
GLASS = ("glass", "#D8F2F8")


def build():
    parts = []
    with s3d.facets(12):
        for i, (lx, ly) in enumerate(((-150, -110), (150, -110), (0, 150))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 26, 300), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_ring", 140, 40), *STEEL), z=280))
        parts.append(s3d.at(s3d.material(s3d.cone("burner_flame", 90, 120, d2=20), *FLAME), z=320))
        parts.append(s3d.at(s3d.material(s3d.sphere("boiler_pot", 300), *COPPER), x=-120, z=300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_neck", 90, 120), *COPPER), x=-120, z=560))
        parts.append(s3d.at(s3d.material(s3d.cylinder("swan_neck_riser", 44, 220), *COPPER), x=-120, z=660))
        parts.append(s3d.at(s3d.material(s3d.cylinder("swan_neck_arm", 44, 300), *COPPER), x=-120, y=0, z=860, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("swan_neck_drop", 44, 200), *COPPER), x=180, z=660))
        parts.append(s3d.at(s3d.material(s3d.sphere("receiving_flask", 200), *GLASS), x=180, z=480))
    return s3d.assembly("alchemy_copper_alembic_still", *parts)
