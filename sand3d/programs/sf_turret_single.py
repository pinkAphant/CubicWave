"""sf_turret_single — 600 x 900 x 480 mm compact single-barrel laser turret.

Chamfered octagonal click-clack mount ring: base 8-gon (d 600, z 0..100)
with a chamfered top, and an offset click ring (8-gon d 520, z 110..170,
10 mm air gap). Faceted housing (chamfered box 320 x 320 x 250, z 170..420)
with a small sensor stub (d 80 x 60, z 420..480) reaching the exact top.
Long 6-gon barrel (d 140, len 900, y -450..450, centre z 290) pierces the
housing along Y and ends in a glowing cyan 8-gon emitter tip (d 100, y
420..480) — the tip sets the +Y extent together with the breech at -450.
"""
import sand3d as s3d

STEEL = ("steel", "#a8abb0")
HOUSING = ("painted_metal", "#5E666E")
DARK = ("painted_metal", "#2E3238")
BARREL = ("painted_metal", "#7A8288")
CYAN = ("light", "#3FE3FF")


def build():
    parts = []

    # Chamfered octagonal mount base: 8-gon loft frustum, z 0..100.
    base = s3d.at(s3d.loft("mount_base",
                           s3d.at(s3d.polygon(8, 600), z=0),
                           s3d.at(s3d.polygon(8, 520), z=100)), z=0)
    parts.append(s3d.material(base, *STEEL))

    # Offset click-clack ring, z 110..170 (10 mm above the base top).
    ring = s3d.at(s3d.extrude("click_ring", s3d.polygon(8, 520), 60), z=110)
    parts.append(s3d.material(ring, *DARK))

    # Faceted housing, z 170..420.
    housing = s3d.at(s3d.chamfer(s3d.box("turret_housing", 320, 320, 250),
                                 40, "top side"), z=170)
    parts.append(s3d.material(housing, *HOUSING))

    # Sensor stub on the housing crown, z 420..480.
    stub = s3d.at(s3d.cylinder("sensor_stub", 80, 60), z=420)
    parts.append(s3d.material(stub, *DARK))

    # Long 6-gon barrel along Y, y -450..450, centre z 290.
    barrel = s3d.at(s3d.extrude("laser_barrel", s3d.polygon(6, 140), 900),
                    ry=90, rz=90, x=0, y=-450, z=290)
    parts.append(s3d.material(barrel, *BARREL))

    # Glowing cyan emitter tip, y 420..480.
    tip = s3d.at(s3d.extrude("emitter_tip", s3d.polygon(8, 100), 60),
                 ry=90, rz=90, x=0, y=390, z=290)
    tip = s3d.material(tip, *CYAN, emission=2.0)
    parts.append(tip)

    # Breech block behind the housing, y -450..-330.
    breech = s3d.at(s3d.box("breech_block", 220, 120, 200), x=0, y=-390, z=190)
    parts.append(s3d.material(breech, *DARK))

    return s3d.assembly("sf_turret_single", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_turret_single.glb")
