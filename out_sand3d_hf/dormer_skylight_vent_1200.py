"""Metric 1200x1500x420 mm pitched-roof operable venting skylight unit seated at z=0: 180 mm tall dark aluminium flashed roof curb with a clear 960x1260 mm daylight shaft, weather gasket, and a real top-hinged sloped glazed skylight sash (s3d.joint('roof_skylight_hinge', skylight_sash, kind='revolute', axis='X', range=(0, 42))) with crank-chain strut detail."""
import sand3d as s3d

W, D, H = 1200, 1500, 420
CURB, CT = 180, 120                 # curb height / curb wall thickness

ALU = ("aluminium", "#353b42")
GLASS = ("glass", "#a6d7f2")
RUBBER = ("rubber", "#2b2e33")


def build():
    # flashed roof curb: front, sides, and a taller back (hinge) wall
    front = s3d.material(s3d.at(s3d.box("curb_front", W, CT, CURB), y=-D / 2 + CT / 2,
                                  z=0), *ALU)
    sides = [s3d.material(s3d.at(s3d.box("curb_side", CT, D - 2 * CT, CURB),
                                  x=sx * (W / 2 - CT / 2), z=0), *ALU)
             for sx in (-1, 1)]
    back = s3d.material(s3d.at(s3d.box("curb_back", W, CT, H), y=D / 2 - CT / 2,
                                z=0), *ALU)

    # weather gasket ring on the curb top
    gasket = [s3d.material(s3d.at(s3d.box("gasket_fb", W - 2 * CT, 40, 12),
                                       y=sy * (D / 2 - CT - 20), z=CURB), *RUBBER)
              for sy in (-1, 1)]
    gasket += [s3d.material(s3d.at(s3d.box("gasket_lr", 40, D - 2 * CT - 80, 12),
                                       x=sx * (W / 2 - CT - 20), z=CURB), *RUBBER)
               for sx in (-1, 1)]

    # sloped sash: lofted glazing between front (low) and back (high) edges
    rise_f, rise_b = 200, 392
    pane = s3d.material(s3d.loft("skylight_pane",
                                 s3d.at(s3d.rect(1060, 14), y=-620, z=rise_f),
                                 s3d.at(s3d.rect(1060, 14), y=620, z=rise_b)),
                        *GLASS, opacity=0.5)
    side_rails = [s3d.material(s3d.wire("sash_side_rail",
                                        [(sx * 570, -640, rise_f - 4),
                                         (sx * 570, 640, rise_b - 4)], 45), *ALU)
                  for sx in (-1, 1)]
    end_rails = [s3d.material(s3d.at(s3d.box("sash_end_rail", 1185, 45, 40),
                                       y=sy * 640,
                                       z=rise_f - 24 + (sy > 0) * (rise_b - rise_f)),
                              *ALU) for sy in (-1, 1)]
    skylight_sash = s3d.group("skylight_sash", pane, *side_rails, *end_rails)

    # crank-chain strut from the back curb to the sash underside
    strut = s3d.material(s3d.wire("crank_chain_strut", [(0, 620, 190), (0, 260, 320)],
                                  16), *ALU)
    crank = s3d.material(s3d.at(s3d.box("crank_handle", 90, 30, 30), y=620, z=160),
                         *ALU)

    s3d.joint("roof_skylight_hinge", skylight_sash, on=s3d.bbox(back, "-Y+Z"),
              kind="revolute", axis="X", range=(0, 42))
    return s3d.assembly("dormer_skylight_vent_1200", front, *sides, back, *gasket,
                        skylight_sash, strut, crank)
