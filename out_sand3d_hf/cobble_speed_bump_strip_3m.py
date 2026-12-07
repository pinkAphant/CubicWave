"""cobble_speed_bump_strip_3m — 3000x460x80 mm bolt-down modular parking/street speed bump.

Seated at z=0: a parabolic-beveled 460 mm deep, 80 mm tall strip of 6 interlocking alternating
black `rubber` (#202226) and yellow `painted_metal` (#e5ba24) 500 mm sections with rounded
crowns and recessed `steel` (#7e858d) anchor washer pockets.
"""
import sand3d as s3d

W, D, H = 3000, 460, 80
RUBBER = ("rubber", "#202226")
YELLOW = ("painted_metal", "#e5ba24")
STEEL = ("steel", "#7e858d")

# parabolic crown, (y, z) sampled from z = 80 * (1 - (y/230)^2)
PROFILE = [(-230, 0), (230, 0), (161, 40), (81, 70), (0, 80), (-81, 70), (-161, 40)]


def build():
    parts = []
    for k in range(6):
        xc = -1250 + k * 500
        sec = s3d.extrude(
            f"bump_section_{k}",
            s3d.poly([(-zz, yy) for yy, zz in PROFILE]), 500)
        sec = s3d.at(sec, ry=90, x=xc - 250, z=0)   # at() places the frame origin
        pocket = s3d.at(s3d.box(f"washer_pocket_{k}", 100, 100, 24), x=xc, y=0, z=68)
        sec = s3d.cut(sec, pocket)
        parts.append(s3d.material(sec, *(RUBBER if k % 2 == 0 else YELLOW)))
        with s3d.facets(8):
            washer = s3d.at(s3d.cylinder(f"anchor_washer_{k}", 80, 10), x=xc, y=0, z=64)
        parts.append(s3d.material(washer, *STEEL))
    return s3d.assembly("cobble_speed_bump_strip_3m", *parts)
