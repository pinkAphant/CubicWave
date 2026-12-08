"""Carnival 16-wedge prize wheel spinner stand seated at z=0 (760x540x1780 mm)."""
import math
import sand3d as s3d

STEEL = ("steel", "#1E2226")
CHROME = ("chrome", "#DCE2E8")
LEATHER = ("leather", "#7C4A2D")
WEDGES = [("painted_metal", "#EF4444"), ("painted_metal", "#FACC15"),
           ("painted_metal", "#2563EB"), ("painted_metal", "#10B981")]


def build():
    parts = []
    with s3d.facets(8):
        # tripod easel legs (two front splayed, one rear)
        for i, (lx, ly, rx, ry) in enumerate(((-300, -220, -60, -40), (300, -220, 60, -40), (0, 260, 0, 60))):
            leg = s3d.material(s3d.wire(f"easel_leg_{i}", [(lx, ly, 0), (rx, ry, 900)], 30), *STEEL)
            parts.append(leg)
        # hub column
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub_column", 60, 880), *STEEL), z=0))
        # 16-wedge wheel: 4 colored ring bands x 4 sectors, 8-gon rings
        with s3d.facets(8):
            for b in range(4):
                r_out = 400 - b * 95
                r_in = r_out - 95
                for k in range(4):
                    a0 = math.radians(k * 90 + 3)
                    a1 = math.radians(k * 90 + 87)
                    pts = [(r_in * math.cos(a0), r_in * math.sin(a0)),
                           (r_out * math.cos(a0), r_out * math.sin(a0)),
                           (r_out * math.cos(a1), r_out * math.sin(a1)),
                           (r_in * math.cos(a1), r_in * math.sin(a1))]
                    wedge = s3d.extrude(f"wedge_{b}_{k}", s3d.poly(pts), 24)
                    wedge = s3d.material(wedge, *WEDGES[(b + k) % 4])
                    wedge = s3d.at(wedge, rx=90, y=12, z=1340)
                    parts.append(wedge)
            # chrome pegs on the rim
            for i in range(8):
                a = math.radians(i * 45)
                peg = s3d.material(s3d.cylinder(f"peg_{i}", 16, 40), *CHROME)
                peg = s3d.at(peg, rx=90, x=380 * math.cos(a), y=-12, z=1340 + 380 * math.sin(a))
                parts.append(peg)
        # top leather flapper
        flapper = s3d.material(s3d.box("flapper", 40, 16, 90), *LEATHER)
        flapper = s3d.at(flapper, y=0, z=1690)
        parts.append(flapper)
        # flapper mount arm from the column top
        parts.append(s3d.at(s3d.material(s3d.box("flapper_arm", 30, 30, 60), *STEEL), y=0, z=1680))
    wheel = s3d.group("wheel_spin_group", *parts[4:])
    s3d.joint("wheel_spin", wheel, on=s3d.bbox(parts[3], "+Y"), kind="revolute", axis="Y", range=(0, 360))
    return s3d.assembly("fest_prize_wheel_spinner", *parts[:4], wheel)
