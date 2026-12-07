"""sf_turret_quad — 1200 x 1500 x 720 mm heavy quad-laser turret.

Reinforced octagonal click-clack base: loft frustum (8-gon d 1200 -> 1080, z
0..140), offset click ring (8-gon d 960, z 150..250) and deck ring (8-gon d
880, z 260..320) — every stacked tier offset 10 mm. Armoured shroud (chamfered
box 480 x 760 x 220, z 330..550) wraps the 2x2 barrel cluster: four 6-gon
barrels (d 140, len 1420, y -630..790) at x = +-220, centres z 360 and 520
(20 mm apart), with glowing cyan 8-gon tips (d 110, y 720..790). Rear
capacitor drum (d 420 x 340, y -500, z 150..490) with an orange band; chamfered
sensor cupola (280 x 280 x 160, z 560..720) reaches exactly z 720.
"""
import sand3d as s3d

STEEL = ("steel", "#a8abb0")
HOUSING = ("painted_metal", "#5E666E")
DARK = ("painted_metal", "#2E3238")
BARREL = ("painted_metal", "#7A8288")
ORANGE = ("painted_metal", "#D85A2A")
CYAN = ("light", "#3FE3FF")

BARREL_YS, BARREL_LEN = -630, 1420
TIP_Y = 720


def build():
    parts = []

    # Reinforced octagonal click-clack base, three offset tiers.
    tier1 = s3d.at(s3d.loft("base_tier1",
                            s3d.at(s3d.polygon(8, 1200), z=0),
                            s3d.at(s3d.polygon(8, 1080), z=140)), z=0)
    parts.append(s3d.material(tier1, *STEEL))
    tier2 = s3d.at(s3d.extrude("click_ring", s3d.polygon(8, 960), 100), z=150)
    parts.append(s3d.material(tier2, *DARK))
    tier3 = s3d.at(s3d.extrude("deck_ring", s3d.polygon(8, 880), 60), z=260)
    parts.append(s3d.material(tier3, *STEEL))

    # Armoured shroud over the barrel cluster, z 330..550.
    shroud = s3d.at(s3d.chamfer(s3d.box("armored_shroud", 480, 760, 220),
                                40, "top side"), z=330)
    parts.append(s3d.material(shroud, *HOUSING))

    # 2x2 barrel cluster: x = +-220, centres z 360 and 520.
    barrels = None
    for k, (bx, bz) in enumerate(((220, 360), (-220, 360),
                                  (220, 520), (-220, 520))):
        barrel = s3d.at(s3d.extrude(f"laser_barrel_{k}", s3d.polygon(6, 140),
                                    BARREL_LEN),
                        ry=90, rz=90, x=bx, y=BARREL_YS, z=bz)
        barrels = barrel if barrels is None else s3d.join(barrels, barrel)
    parts.append(s3d.material(barrels, *BARREL))

    # Glowing cyan emitter tips, y 720..790.
    tips = None
    for k, (bx, bz) in enumerate(((220, 360), (-220, 360),
                                  (220, 520), (-220, 520))):
        tip = s3d.at(s3d.extrude(f"emitter_tip_{k}", s3d.polygon(8, 110), 70),
                     ry=90, rz=90, x=bx, y=TIP_Y, z=bz)
        tips = tip if tips is None else s3d.join(tips, tip)
    parts.append(s3d.material(tips, *CYAN, emission=2.0))

    # Rear capacitor drum with orange band.
    drum = s3d.at(s3d.cylinder("capacitor_drum", 420, 340), x=0, y=-500, z=150)
    parts.append(s3d.material(drum, *DARK))
    band = s3d.at(s3d.cylinder("drum_band", 440, 60), x=0, y=-490, z=300)
    parts.append(s3d.material(band, *ORANGE))

    # Chamfered sensor cupola, z 560..720.
    cupola = s3d.at(s3d.chamfer(s3d.box("sensor_cupola", 280, 280, 160),
                                30, "top side"), z=560)
    parts.append(s3d.material(cupola, *DARK))

    return s3d.assembly("sf_turret_quad", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_turret_quad.glb")
