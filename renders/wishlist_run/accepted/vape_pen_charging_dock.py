"""Upright aluminium USB-C desktop vape charging dock holding a chrome pen with cyan halo."""
import sand3d as s3d

ALU = ("aluminium", "#383E46")
CHROME = ("chrome", "#B8C0C8")
CYAN = ("light", "#50E4FF")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        # Weighted rubber-footed aluminium dock base (56 x 56 x 18 at z=0)
        foot = s3d.at(s3d.material(s3d.cylinder("dock_foot", 56, 10), *RUBBER), z=0)
        base = s3d.at(s3d.material(s3d.cylinder("dock_base", 56, 10), *ALU), z=10)
        # Angled upright cradle sleeve (z=20..64)
        cradle = s3d.at(s3d.material(s3d.cylinder("dock_cradle", 34, 44), *ALU), z=20)
        # Glowing cyan halo ring around cradle (z=64..74)
        halo = s3d.at(s3d.material(s3d.cylinder("halo_ring", 38, 10), *CYAN), z=64)
        # Docked chrome cylinder vape pen (d=22, z=20..134)
        pen = s3d.at(s3d.material(s3d.cylinder("vape_pen", 22, 114), *CHROME), z=20)
        parts.extend([foot, base, cradle, halo, pen])

    return s3d.assembly("vape_pen_charging_dock", *parts)
