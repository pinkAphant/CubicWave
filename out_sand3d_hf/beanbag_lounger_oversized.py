"""Oversized round crash-pad beanbag lounger 1180x1180x620 mm."""
import sand3d as s3d

VEL = ("velvet", "#39556E")
VEL2 = ("velvet", "#44627E")


def build():
    with s3d.facets(16):
        # 16-gon rings rotated half a step (rz=180/16) so both axes span the chord:
        # d=1204 -> 1204*cos(pi/16) = 1180.5 mm extent on X and Y
        rot = 180 / 16
        base = s3d.at(s3d.circle(1040), z=0, rz=rot)
        rim = s3d.at(s3d.circle(1204), z=280, rz=rot)
        collar = s3d.at(s3d.circle(1204), z=620, rz=rot)
        body = s3d.material(s3d.loft("lounger_body", base, rim, collar), *VEL)
        # Sunken center seat bowl carved from the top
        bowl = s3d.at(s3d.cone("seat_bowl_tool", 700, 260, d2=780), z=380)
        body = s3d.cut(body, bowl)
        # Seat inset disc large enough to intersect the bowl wall
        seat = s3d.material(s3d.cylinder("seat_inset", 716, 40), *VEL2)
        seat = s3d.at(seat, z=380)
    return s3d.assembly("beanbag_lounger_oversized", body, seat)
