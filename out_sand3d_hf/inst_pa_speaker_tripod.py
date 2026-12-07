"""Rugged live-sound trapezoidal PA loudspeaker on a heavy steel tripod floor stand."""
import math
import sand3d as s3d

STEEL = ("steel", "#24272B")
MOLDED_PLASTIC = ("plastic", "#2A2D33")
GRILLE = ("painted_metal", "#1A1C20")
HORN_DARK = ("rubber", "#16181B")
SILVER_BADGE = ("brushed_steel", "#B8BEC6")

W, D, H = 720, 720, 1720


def build():
    parts = []
    with s3d.facets(6):
        collar = s3d.at(s3d.material(s3d.cylinder("tripod_collar", 58, 74), *STEEL), z=420)
        parts.append(collar)

        leg_r = 410
        for idx, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            fx = round(leg_r * math.cos(rad))
            fy = round(leg_r * math.sin(rad))
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_foot_{idx+1}", 36, 22), *HORN_DARK),
                x=fx, y=fy, z=0,
            )
            dx, dy, dz = -fx, -fy, 440 - idx * 6
            length = round(math.hypot(math.hypot(dx, dy), dz)) + 10
            yaw = round(math.degrees(math.atan2(dy, dx)), 2)
            pitch = round(math.degrees(math.atan2(math.hypot(dx, dy), dz)), 2)
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_leg_{idx+1}", 24, length), *STEEL),
                x=fx, y=fy, z=10,
                ry=pitch, rz=yaw,
            )
            bx, by, bz = round(fx * 0.52), round(fy * 0.52), 215
            blen = round(math.hypot(math.hypot(bx, by), bz - 160)) + 10
            byaw = round(math.degrees(math.atan2(by, bx)), 2)
            bpitch = round(math.degrees(math.atan2(math.hypot(bx, by), bz - 160)), 2)
            brace = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_brace_{idx+1}", 16, blen), *STEEL),
                x=0, y=0, z=160 + idx * 4,
                ry=bpitch, rz=byaw,
            )
            parts.extend([foot, leg, brace])

        mast_lower = s3d.at(s3d.material(s3d.cylinder("stand_mast_lower", 42, 520), *STEEL), z=140)
        mast_collar = s3d.at(s3d.material(s3d.cylinder("mast_lock_collar", 52, 42), *HORN_DARK), z=650)
        mast_upper = s3d.at(s3d.material(s3d.cylinder("stand_mast_upper", 34, 370), *STEEL), z=686)
        pole_cup = s3d.at(s3d.material(s3d.cylinder("speaker_pole_mount", 64, 48), *STEEL), z=1044)
        parts.extend([mast_lower, mast_collar, mast_upper, pole_cup])

    trap_pts = [
        (-205, -172),
        (205, -172),
        (145, 180),
        (-145, 180),
    ]
    cab_prof = s3d.poly(trap_pts, chamfer=18)
    cabinet = s3d.extrude("pa_cabinet_shell", cab_prof, 640)
    cabinet = s3d.at(s3d.material(cabinet, *MOLDED_PLASTIC), z=1080)
    parts.append(cabinet)

    grille = s3d.at(s3d.material(s3d.box("front_grille", 352, 16, 560), *GRILLE), x=0, y=-178, z=1120)
    parts.append(grille)

    with s3d.facets(12):
        woofer_ring = s3d.at(
            s3d.material(s3d.cylinder("woofer_cone_ring", 256, 12), *HORN_DARK),
            x=0, y=-182, z=1270, rx=90,
        )
        horn_flange = s3d.at(
            s3d.material(s3d.box("tweeter_horn_flange", 230, 12, 118), *HORN_DARK),
            x=0, y=-188, z=1530,
        )
        badge = s3d.at(
            s3d.material(s3d.box("brand_badge", 64, 10, 22), *SILVER_BADGE),
            x=0, y=-190, z=1145,
        )
        parts.extend([woofer_ring, horn_flange, badge])

    for side, sx, rz in (("left", -182, 10), ("right", 182, -10)):
        handle = s3d.at(
            s3d.material(s3d.box(f"side_handle_{side}", 24, 120, 44), *HORN_DARK),
            x=sx, y=0, z=1370, rz=rz,
        )
        parts.append(handle)

    return s3d.assembly("inst_pa_speaker_tripod", *parts)
