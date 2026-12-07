"""Jointed Chainsaw (2H) — industrial amber chainsaw with clutch cover, loop handle, guide bar, sprockets, and 30 chain links ported from threejs-khr-melee, ~980 mm tall, seated at z=0."""
import math
import sand3d as s3d

AMBER = ("painted_metal", "#D59A27")
STEEL = ("brushed_steel", "#B8C2CC")
DARK_STEEL = ("steel", "#3F4B59")
GRIP = ("rubber", "#2B2D30")
WRAP = ("rubber", "#17181B")


def build():
    parts = []
    # Parameters in mm (from MELEE_PRESETS['chainsaw'])
    grip_len = 180.0
    grip_r = 22.0
    grip_ribs = 5
    bar_len = 620.0
    link_count = 30

    with s3d.facets(12):
        # Rear butt cap seated at z=0
        butt = s3d.material(
            s3d.cone("pommel_butt_cap", grip_r * 1.84, 10.0, d2=grip_r * 2.14),
            *DARK_STEEL,
        )
        parts.append(s3d.at(butt, z=0.0))

        # Rear ribbed pistol grip
        z_grip_bot = 8.0
        grip = s3d.material(
            s3d.cone("grip_core", grip_r * 2.12, grip_len, d2=grip_r * 2.0),
            *GRIP,
        )
        parts.append(s3d.at(grip, z=z_grip_bot))

        for i in range(grip_ribs):
            t = i / (grip_ribs - 1)
            rz = z_grip_bot + grip_len * (0.09 + 0.82 * t)
            rib = s3d.material(s3d.cylinder(f"grip_wrap_{i}", grip_r * 2.22, 9.0), *WRAP)
            parts.append(s3d.at(rib, z=rz - 4.5))

        z_base = z_grip_bot + grip_len
        collar = s3d.material(
            s3d.cone("guard_tang_collar", grip_r * 2.24, 14.0, d2=grip_r * 2.08),
            *DARK_STEEL,
        )
        parts.append(s3d.at(collar, z=z_base - 4.0))

    # Amber engine chassis + clutch cover + recoil pull
    engine = s3d.material(s3d.box("chainsaw_engine", 130.0, 190.0, 160.0), *AMBER)
    parts.append(s3d.at(engine, z=z_base))

    with s3d.facets(12):
        cover = s3d.material(s3d.cylinder("chainsaw_cover", 146.0, 18.0), *DARK_STEEL)
        parts.append(s3d.at(cover, x=65.0, z=z_base + 78.0, ry=90.0))

    recoil = s3d.material(s3d.box("chainsaw_recoil", 40.0, 75.0, 35.0), *GRIP)
    parts.append(s3d.at(recoil, y=-30.0, z=z_base + 158.0))

    # Front loop wrap-around handle (torus arc)
    with s3d.facets(12):
        loop_handle = s3d.material(s3d.torus("chainsaw_front_handle", 170.0, 24.0), *GRIP)
        parts.append(s3d.at(loop_handle, y=60.0, z=z_base + 150.0, rx=90.0))

    # Guide bar
    bar_base = z_base + 120.0
    guide_bar = s3d.material(s3d.box("chainsaw_guide_bar", 26.0, 68.0, bar_len), *DARK_STEEL)
    parts.append(s3d.at(guide_bar, z=bar_base))

    # Drive & nose sprockets
    sprocket_r = 47.0
    with s3d.facets(12):
        for label, sz in (("drive", bar_base), ("nose", bar_base + bar_len)):
            sp = s3d.material(s3d.cylinder(f"chainsaw_{label}_sprocket", sprocket_r * 2.0, 38.0), *STEEL)
            parts.append(s3d.at(sp, x=-19.0, z=sz, ry=90.0))

    # 30 articulated chain links + alternating cutter teeth around bar perimeter
    center_z = bar_base + bar_len * 0.5
    radius_z = bar_len * 0.5
    with s3d.facets(4):
        for i in range(link_count):
            theta = (i / link_count) * math.tau
            lz = center_z + math.cos(theta) * radius_z
            ly = math.sin(theta) * sprocket_r
            dz = -math.sin(theta) * radius_z
            dy = math.cos(theta) * sprocket_r
            ang_deg = math.degrees(math.atan2(dy, dz))

            plate = s3d.material(s3d.box(f"chain_plate_{i:02d}", 43.0, 12.0, 28.0), *STEEL)
            parts.append(s3d.at(plate, y=ly, z=lz - 14.0, rx=-ang_deg))

            if i % 2 == 0:
                # Outward normal on ellipse
                ny = math.sin(theta)
                nz = math.cos(theta) * (sprocket_r / radius_z)
                nmag = math.hypot(ny, nz) or 1.0
                ny /= nmag
                nz /= nmag
                tooth = s3d.material(s3d.cone(f"chain_tooth_{i:02d}", 22.0, 26.0, d2=2.0), *DARK_STEEL)
                t_rx = -math.degrees(math.atan2(ny, nz))
                parts.append(s3d.at(tooth, y=ly + ny * 8.0, z=lz + nz * 8.0, rx=t_rx))

    asm = s3d.assembly("melee_chainsaw", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
