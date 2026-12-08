"""Spooky skull-lattice crust pumpkin pie in dish seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#1E2226")
OAK_FILLING = ("oak", "#EA580C")
OAK_CRUST = ("oak", "#D9A05B")


def build():
    with s3d.facets(8):
        pan = s3d.material(s3d.cone("fluted_pie_pan", 250, 32, d2=220), *CERAMIC)
        filling = s3d.at(s3d.material(s3d.cylinder("spiced_pumpkin_filling", 216, 14), *OAK_FILLING), z=28)
        parts = [pan, filling]

    # Skull-and-bones pastry lattice strips
    for i, (lx, ly, w, d) in enumerate([
        (0, 0, 180, 18),
        (0, 0, 18, 180),
        (-45, -45, 18, 60),
        (45, -45, 18, 60),
        (-45, 45, 18, 60),
        (45, 45, 18, 60),
    ]):
        strip = s3d.material(s3d.box(f"pastry_lattice_{i}", w, d, 10), *OAK_CRUST)
        parts.append(s3d.at(strip, x=lx, y=ly, z=42))

    return s3d.assembly("hallow_pumpkin_pie_skull_crust", *parts)
