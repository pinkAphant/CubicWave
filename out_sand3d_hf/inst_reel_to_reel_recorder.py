"""Vintage upright studio reel-to-reel analog tape deck with twin 210 mm aluminium reels."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#684226")
BRUSHED = ("brushed_steel", "#C8CDD3")
ALUM = ("aluminium", "#D8DDE3")
TAPE_BROWN = ("leather", "#3E2618")
RUBBER = ("rubber", "#202226")
VU_AMBER = ("light", "#FFCC66")
DARK_METAL = ("painted_metal", "#25282E")

W, D, H = 440, 240, 480


def build():
    parts = []
    with s3d.facets(6):
        for idx, (fx, fy) in enumerate(((-175, -60), (175, -60), (-175, 80), (175, 80))):
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"rubber_foot_{idx+1}", 34, 20), *RUBBER),
                x=fx, y=fy, z=0,
            )
            parts.append(foot)

    # Walnut wraparound chassis z=18 .. 480 (width 440, depth 196 at y=22 so y=-76..+120)
    chassis = s3d.at(s3d.material(s3d.box("walnut_chassis", 440, 196, 462), *WALNUT), y=22, z=18)
    parts.append(chassis)

    faceplate = s3d.at(s3d.material(s3d.box("brushed_faceplate", 408, 18, 428), *BRUSHED), x=0, y=-84, z=34)
    parts.append(faceplate)

    ctrl_strip = s3d.at(s3d.material(s3d.box("transport_bezel", 390, 12, 138), *DARK_METAL), x=0, y=-96, z=44)
    parts.append(ctrl_strip)

    # Twin 210 mm dia 3-spoke aluminium open tape reels (center x=±106, z=346)
    with s3d.facets(10):
        for side, rx in (("left", -106), ("right", 106)):
            tape_pack = s3d.at(
                s3d.material(s3d.cylinder(f"tape_pack_{side}", 162, 16), *TAPE_BROWN),
                x=rx, y=-90, z=346, rx=90,
            )
            reel_rim = s3d.at(
                s3d.material(s3d.tube(f"reel_rim_{side}", 210, 184, 12), *ALUM),
                x=rx, y=-104, z=346, rx=90,
            )
            reel_hub = s3d.at(
                s3d.material(s3d.cylinder(f"reel_hub_{side}", 66, 20), *ALUM),
                x=rx, y=-98, z=346, rx=90,
            )
            parts.extend([tape_pack, reel_rim, reel_hub])
            for sp_i, ang in enumerate((0, 120, 240)):
                spoke = s3d.at(
                    s3d.material(s3d.box(f"reel_spoke_{side}_{sp_i+1}", 16, 10, 62), *ALUM),
                    x=rx + round(32 * math.sin(math.radians(ang))),
                    y=-105,
                    z=346 + round(32 * math.cos(math.radians(ang))),
                    ry=ang,
                )
                parts.append(spoke)

    head_block = s3d.at(s3d.material(s3d.box("head_block_cover", 148, 22, 72), *BRUSHED), x=0, y=-100, z=184)
    parts.append(head_block)
    with s3d.facets(6):
        for side, rx in (("left", -138), ("right", 138)):
            roller = s3d.at(
                s3d.material(s3d.cylinder(f"tension_roller_{side}", 26, 22), *ALUM),
                x=rx, y=-90, z=214, rx=90,
            )
            parts.append(roller)

    for side, vx in (("left", -64), ("right", 64)):
        bezel = s3d.at(s3d.material(s3d.box(f"vu_bezel_{side}", 88, 12, 54), *DARK_METAL), x=vx, y=-104, z=114)
        glow = s3d.at(s3d.material(s3d.box(f"vu_meter_{side}", 72, 10, 38), *VU_AMBER), x=vx, y=-110, z=122)
        parts.extend([bezel, glow])

    for idx, kx in enumerate((-152, -108, -64, -20, 24)):
        lever = s3d.at(
            s3d.material(s3d.box(f"transport_key_{idx+1}", 28, 18, 26), *ALUM),
            x=kx, y=-108, z=56,
        )
        parts.append(lever)

    with s3d.facets(6):
        for idx, kx in enumerate((96, 152)):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"gain_knob_{idx+1}", 30, 18), *ALUM),
                x=kx, y=-98, z=68, rx=90,
            )
            parts.append(knob)

    return s3d.assembly("inst_reel_to_reel_recorder", *parts)
