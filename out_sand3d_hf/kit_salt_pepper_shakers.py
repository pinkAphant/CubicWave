"""kit_salt_pepper_shakers — paired retro glass shakers in a walnut tray with chrome handle."""
import sand3d as s3d

GLASS = ("glass", "#D8EDF0")
SALT = ("snow", "#F5F5F2")
PEPPER = ("soil", "#36302B")
CHROME = ("chrome", "#DCE0E6")
WALNUT = ("walnut", "#684326")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("walnut_table_tray", 132, 74, 16), *WALNUT), z=0)
    parts.append(tray)
    for sx, core_mat, name in ((-32, SALT, "salt"), (32, PEPPER, "pepper")):
        shaker = s3d.at(s3d.box(f"{name}_glass_shaker", 48, 48, 80), x=sx, z=16)
        shaker = s3d.shell(shaker, 8, open="+Z")
        parts.append(s3d.material(shaker, *GLASS))
        core = s3d.at(s3d.box(f"{name}_fill_core", 30, 30, 68), x=sx, z=20)
        parts.append(s3d.material(core, *core_mat))
        with s3d.facets(8):
            cap = s3d.at(s3d.dome(f"{name}_chrome_dome_cap", 52, 16), x=sx, z=92)
        parts.append(s3d.material(cap, *CHROME))
    post = s3d.at(s3d.cylinder("center_chrome_ring_post", 16, 12), z=16)
    parts.append(s3d.material(post, *CHROME))
    return s3d.assembly("kit_salt_pepper_shakers", *parts)
