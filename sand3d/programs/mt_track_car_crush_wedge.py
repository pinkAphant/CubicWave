"""mt_track_car_crush_wedge - 3000 x 3000 x 1000 mm steel grate wedge ramp for crushing cars.

Right-triangle side profile (drive-on edge at y=-1500, z=0, rising to z=1000 at y=+1500), steel
grate body with cross slats proud of the slope and a yellow side rail on each side. One island.
"""
import sand3d as s3d

STEEL = ("steel", "#9aa0a6")
SLAT = ("steel", "#4a4d52")
YELLOW = ("painted_metal", "#e8c21a")


def prism(name, pts, width, x):
    """Side profile pts (depth, height) in mm, `width` wide along X, centred on x, base at z=0, front at y=-1500."""
    p = s3d.extrude(name, s3d.poly(pts), width)  # profile in XY, pushed up Z
    p = s3d.at(p, rx=90, rz=90)  # profile X -> Y (depth), profile Y -> Z (height), width along X
    return s3d.at(p, x=x - width // 2, y=-1500, z=0, anchor="-X-Y-Z")


def parts():
    parts = []
    # body: slope from (0,0) to (2990,990)
    body = prism("grate_body", [(0, 0), (2990, 0), (2990, 990)], 2800, 0)
    parts.append(body)
    for sx, nm in ((1, "rail_right"), (-1, "rail_left")):
        r = prism(nm, [(0, 0), (3000, 0), (3000, 1000), (0, 60)], 120, sx * 1440)
        parts.append(r)
    return parts


def build():
    body, r, l = parts()
    s3d.material(body, *STEEL)
    s3d.material(r, *YELLOW)
    s3d.material(l, *YELLOW)
    return s3d.assembly("mt_track_car_crush_wedge", body, r, l)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/mt_track_car_crush_wedge.glb")
