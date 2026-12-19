"""Upright aluminium USB-C desktop vape charging dock with docked chrome pen and cyan halo."""
import sand3d as s3d

ALU = ("aluminium", "#383E46")
CHROME = ("chrome", "#B8C0C8")
CYAN = ("light", "#50E4FF")


def build():
    parts = []
    with s3d.facets(10):
        # Brushed aluminium dock base seated at z=0
        dock_base = s3d.at(
            s3d.material(s3d.cylinder("dock_base", 56, 14), *ALU),
            z=0,
        )
        # Cyan halo ring seated on top of dock base
        halo_ring = s3d.at(
            s3d.material(s3d.torus("halo_ring", 36, 10), *CYAN),
            z=14,
        )
        # Docked chrome cylinder vape pen standing upright in halo
        vape_pen = s3d.at(
            s3d.material(s3d.cylinder("chrome_vape_pen", 14, 120), *CHROME),
            z=14,
        )
        parts.extend([dock_base, halo_ring, vape_pen])

    return s3d.assembly("vape_pen_charging_dock", *parts)
