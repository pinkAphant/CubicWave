"""sf_radar_dish — 2400 x 2400 x 3000 mm faceted octagonal hangar radar pedestal.

Chamfered dark base slab 2400 x 2400 x 300 (z 0..300). Octagonal pedestal
(12-gon d 1000, z 300..1900) with a yellow hazard band, a mount plate
(600 x 600 x 60, z 1900..1960) and a round boss (d 300, z 1960..2100). The
low-poly parabolic dish is a 3-section 8-gon loft (hub d 300 at t 0, mid
d 1000 at t 300, rim d 2000 at t 800) tilted ry=60 toward +X with its hub
at the (-500, 0, 1734), so the rim crown peaks exactly at z 3000. A faceted
feed horn (12-gon d 140, len 500) rides the dish axis to the rim centre.
"""
import sand3d as s3d

DARK = ("painted_metal", "#2E3238")
PEDESTAL = ("painted_metal", "#5E666E")
YELLOW = ("painted_metal", "#E8C21A")
DISH = ("painted_metal", "#C9CDD2")
ORANGE = ("painted_metal", "#D85A2A")
STEEL = ("steel", "#a8abb0")

HUB_X, HUB_Z, TILT = -500, 1734, 60


def build():
    parts = []

    # Chamfered base slab.
    base = s3d.at(s3d.chamfer(s3d.box("radar_base", 2400, 2400, 300),
                              150, "top side"), z=0)
    parts.append(s3d.material(base, *DARK))

    # Octagonal pedestal and yellow hazard band.
    pedestal = s3d.at(s3d.extrude("radar_pedestal", s3d.polygon(8, 1000), 1300),
                      z=300)
    parts.append(s3d.material(pedestal, *PEDESTAL))
    band = s3d.at(s3d.extrude("pedestal_band", s3d.polygon(8, 1020), 120),
                  z=330)
    parts.append(s3d.material(band, *YELLOW))

    # Mount plate and round boss under the dish hub.
    plate = s3d.at(s3d.box("mount_plate", 600, 600, 60), z=1600)
    boss = s3d.at(s3d.cylinder("mount_boss", 300, 74), z=1660)
    mount = s3d.join(plate, boss)
    parts.append(s3d.material(mount, *STEEL))

    # Low-poly parabolic dish: 8-gon loft along +Z, tilted toward +X.
    s_hub = s3d.at(s3d.polygon(8, 300), z=0)
    s_mid = s3d.at(s3d.polygon(8, 1000), z=300)
    s_rim = s3d.at(s3d.polygon(8, 2000), z=800)
    dish = s3d.at(s3d.loft("radar_dish", s_hub, s_mid, s_rim),
                  ry=TILT, x=HUB_X, z=HUB_Z)
    parts.append(s3d.material(dish, *DISH))

    # Faceted feed horn along the dish axis, tip at the rim centre.
    horn = s3d.at(s3d.extrude("feed_horn", s3d.polygon(12, 140), 500),
                  ry=TILT, x=-240, y=0, z=1884)
    parts.append(s3d.material(horn, *ORANGE))

    # Small steel counterweight box on the base behind the pedestal.
    weight = s3d.at(s3d.box("counterweight", 400, 800, 250), x=800, z=0)
    parts.append(s3d.material(weight, *STEEL))

    return s3d.assembly("sf_radar_dish", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_radar_dish.glb")
