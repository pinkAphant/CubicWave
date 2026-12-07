"""garage_air_compressor_60gal — 640x640x1680 mm vertical 60-gallon shop air compressor at z=0.

Three welded red painted_metal (#C42B24) steel foot brackets support a tall vertical
cylindrical pressure tank with domed ends (d=520, facets(16)), side brass drain petcock
+ pressure-regulator manifold with twin dial gauges, topped by a heavy steel mounting
plate carrying a black cast-steel twin-cylinder finned pump head, cylindrical electric
drive motor, and a caged steel belt-flywheel guard.
"""
import math

import sand3d as s3d

RED = ("painted_metal", "#C42B24")
STEEL = ("brushed_steel", "#C4C9CF")
BLACK = ("painted_metal", "#26282C")
BRASS = ("brass", "#C89A4E")
CREAM = ("plastic", "#E8E4D8")


def build():
    parts = []
    with s3d.facets(16):
        # three welded foot brackets (radial tripod, 120 deg apart)
        feet = []
        for i, ang in enumerate((0, 120, 240)):
            a = math.radians(ang)
            x, y = int(265 * math.cos(a)), int(265 * math.sin(a))
            foot = s3d.wire(f"foot_bracket_{i}", [(0, 0, 60), (x, y, 22)], 40)
            feet.append(s3d.material(foot, *RED))
            pad = s3d.at(s3d.box(f"foot_pad_{i}", 110, 110, 12), x=x, y=y, z=0)
            feet.append(s3d.material(pad, *RED))
        parts += feet

        # tall vertical cylindrical tank with domed ends
        tank = s3d.at(s3d.cylinder("pressure_tank", 520, 1240), z=160)
        parts.append(s3d.material(tank, *RED))
        dome_b = s3d.at(s3d.dome("tank_bottom_dome", 520, 90), z=70)
        parts.append(s3d.material(dome_b, *RED))
        # flipped dome forms the crown; sit it on the tank top
        dome_t = s3d.at(s3d.dome("tank_top_dome", 520, 90), z=1400)
        parts.append(s3d.material(dome_t, *RED))

        # side brass drain petcock low on the tank (extends -Y from anchor)
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("drain_petcock", 26, 70), x=0, y=-250, z=200, rx=90), *BRASS))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("petcock_knob", 40, 26), x=0, y=-290, z=200, rx=90), *BLACK))

        # regulator manifold + twin dial gauges at chest height
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("regulator_manifold", 60, 120), x=0, y=-190, z=900, rx=90),
            *BRASS))
        for i, xx in enumerate((-70, 70)):
            stem = s3d.wire(f"gauge_stem_{i}", [
                (int(xx * 0.5), -200, 925), (xx, -285, 1000)], 11)
            parts.append(s3d.material(stem, *BRASS))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"gauge_dial_{i}", 76, 26), x=xx, y=-280, z=1010, rx=90),
                *CREAM))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"gauge_bezel_{i}", 84, 12), x=xx, y=-278, z=1010, rx=90),
                *STEEL))

        # heavy top mounting plate
        plate = s3d.at(s3d.box("mounting_plate", 640, 640, 30), z=1490)
        parts.append(s3d.material(plate, *STEEL))

        # black cast-steel twin-cylinder finned pump head
        pump = s3d.at(s3d.box("pump_block", 260, 200, 130), x=-100, z=1520)
        parts.append(s3d.material(pump, *BLACK))
        with s3d.facets(12):
            for i, xx in enumerate((-160, -40)):
                cyl = s3d.at(s3d.cylinder(f"pump_cylinder_{i}", 110, 148), x=xx, z=1500)
                parts.append(s3d.material(cyl, *BLACK))
                for f in range(3):
                    fin = s3d.at(s3d.cylinder(f"pump_fin_{i}_{f}", 124 - f * 4, 8),
                                 x=xx, z=1646 + f * 8)
                    parts.append(s3d.material(fin, *STEEL))

        # cylindrical electric drive motor (axis along Y, extends -Y from y=0)
        motor = s3d.at(s3d.cylinder("drive_motor", 150, 260), x=170, y=0, z=1500, rx=90)
        parts.append(s3d.material(motor, *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("motor_endcap", 120, 40), x=170, y=-260, z=1500, rx=90),
            *BLACK))

        # caged steel belt-flywheel guard wrapping motor-to-pump
        for xx, ptag in ((-110, "a"), (40, "b"), (190, "c")):
            post = s3d.at(s3d.box(f"guard_post_{ptag}", 16, 20, 246), x=xx, y=40, z=1434)
            parts.append(s3d.material(post, *STEEL))
        for i, zz in enumerate(range(1548, 1637, 40)):
            bar = s3d.at(s3d.box(f"guard_bar_{i}", 300, 20, 14), x=40, y=40, z=zz)
            parts.append(s3d.material(bar, *STEEL))

    return s3d.assembly("garage_air_compressor_60gal", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/garage_air_compressor_60gal.glb")
