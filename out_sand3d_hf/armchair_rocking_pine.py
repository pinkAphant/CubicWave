"""Classic slatted pine rocking chair 660x860x1040 mm."""
import sand3d as s3d

PINE = ("pine", "#B58754")
FAB = ("fabric", "#A84A3B")


def build():
    parts = []
    # Curved-profile rocker runners extruded along Y (rx=90 sends the sweep toward -Y)
    rocker_prof = s3d.poly([(-20, 0), (-20, 45), (-12, 62), (0, 66), (12, 62), (20, 45), (20, 0)], fillet=8)
    for i, rx in enumerate((-270, 270)):
        runner = s3d.material(s3d.extrude("rocker_runner_%d" % i, rocker_prof, 860), *PINE)
        runner = s3d.at(runner, x=rx, y=430, z=0, rx=90)
        parts.append(runner)
    # Front posts carry the arms; rear posts rise to the headrest
    for i, (px, py, top) in enumerate(((-270, -250, 670), (270, -250, 670), (-270, 250, 1020), (270, 250, 1020))):
        with s3d.facets(8):
            post = s3d.material(s3d.cylinder("upright_post_%d" % i, 38, top - 40), *PINE)
        post = s3d.at(post, x=px, y=py, z=40)
        parts.append(post)
    # Front stretcher linking the posts below the seat
    stretcher = s3d.material(s3d.box("front_stretcher", 510, 30, 30), *PINE)
    stretcher = s3d.at(stretcher, y=-250, z=380)
    parts.append(stretcher)
    # Contoured slab seat
    seat = s3d.material(s3d.box("slab_seat", 560, 520, 35), *PINE)
    seat = s3d.at(seat, z=410)
    seat = s3d.chamfer(seat, 18)
    parts.append(seat)
    # Curved paddle arms overlapping the front posts below their tops
    for i, rx in enumerate((-270, 270)):
        paddle = s3d.material(s3d.box("paddle_arm_%d" % i, 120, 400, 24), *PINE)
        paddle = s3d.at(paddle, x=rx, y=-120, z=640)
        paddle = s3d.chamfer(paddle, 12)
        parts.append(paddle)
    # Five vertical back spindles rising into the headrest rail
    for i in range(5):
        sx = -160 + i * 80
        with s3d.facets(8):
            sp = s3d.material(s3d.cylinder("back_spindle_%d" % i, 30, 580), *PINE)
        sp = s3d.at(sp, x=sx, y=250, z=440)
        parts.append(sp)
    # Arched headrest rail: full arch profile plate stood upright via rx=90
    arch = s3d.poly([(-300, 0), (-300, 30), (-200, 30), (-60, 28), (0, 22),
                     (60, 28), (200, 30), (300, 30), (300, 0)], fillet=8)
    rail = s3d.material(s3d.extrude("headrest_rail", arch, 30), *PINE)
    rail = s3d.at(rail, y=265, z=1010, rx=90)
    parts.append(rail)
    # Tie-on fabric seat pad
    pad = s3d.material(s3d.box("fabric_seat_pad", 500, 460, 45), *FAB)
    pad = s3d.at(pad, z=445)
    pad = s3d.chamfer(pad, 20)
    parts.append(pad)
    return s3d.assembly("armchair_rocking_pine", *parts)
