"""380x740x740 mm wide drag-racing slick tire and wheel seated at z=0."""
import sand3d as s3d

RUBBER = ("rubber", "#1d1f22")
RIM = ("painted_metal", "#26282c")
SCREWS = ("aluminium", "#c8d0d6")


def build():
    with s3d.facets(14):
        # Smooth-tread fat slick tire (740 dia x 380 wide)
        tire = s3d.at(s3d.material(s3d.cylinder("slick_tire", 740, 380), *RUBBER), z=370, rx=90)
        # 15-inch rim barrel (380 dia x 360 wide)
        rim = s3d.at(s3d.material(s3d.cylinder("rim_barrel", 380, 360), *RIM), z=190, rx=90)
        # Rim face dish + center hub cap
        face = s3d.at(s3d.material(s3d.cylinder("rim_face", 340, 24), *RIM), y=-176, z=170, rx=90)
        hub = s3d.at(s3d.material(s3d.cylinder("center_hub", 110, 40), *RIM), y=-196, z=190, rx=90)
        # 8 beadlock screws around the rim face
        screws = []
        for i in range(8):
            import math
            ang = i * (2 * math.pi / 8)
            sx = round(130 * math.cos(ang))
            sz = 190 + round(130 * math.sin(ang))
            screws.append(s3d.at(s3d.material(s3d.cylinder(f"bead_screw_{i}", 24, 16), *SCREWS), x=sx, y=-184, z=sz, rx=90))
    return s3d.assembly("wheel_drag_slick_wrinkle", tire, rim, face, hub, *screws)
