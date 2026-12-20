"""Heavy variable autotransformer (Variac) dial unit with ventilated cage and copper toroid."""
import sand3d as s3d

METAL = ("painted_metal", "#383C42")
COPPER = ("copper", "#C67B48")
KNOB_BLK = ("plastic", "#222428")


def build():
    parts = []
    with s3d.facets(8):
        # Bottom base plate (220x220x16 at z=0)
        base_plate = s3d.at(
            s3d.material(s3d.box("variac_base_plate", 220, 220, 16), *METAL),
            z=0,
        )
        # Ventilated cylindrical cage housing (hollowed cylinder z=16..140)
        cage_outer = s3d.at(s3d.cylinder("variac_cage_outer", 220, 124), z=16)
        cage_inner = s3d.at(s3d.cylinder("variac_cage_inner", 188, 124), z=16)
        cage = s3d.material(s3d.cut(cage_outer, cage_inner), *METAL)
        parts.extend([base_plate, cage])

        # Copper toroidal winding visible inside cage (z=16..100)
        toroid = s3d.at(
            s3d.material(s3d.torus("copper_toroid_winding", 160, 48), *COPPER),
            z=16,
        )
        parts.append(toroid)

        # Top cap plate (z=140..156)
        top_plate = s3d.at(
            s3d.material(s3d.box("variac_top_plate", 220, 220, 16), *METAL),
            z=140,
        )
        parts.append(top_plate)

        # Large calibrated voltage knob (z=156..215)
        with s3d.facets(16):
            knob = s3d.at(
                s3d.material(s3d.cylinder("voltage_knob", 110, 50), *KNOB_BLK),
                z=156,
            )
            parts.append(knob)

        # Knob pointer indicator (z=180..215)
        pointer = s3d.at(
            s3d.material(s3d.box("knob_pointer", 16, 44, 35), *KNOB_BLK),
            y=-24,
            z=180,
        )
        parts.append(pointer)

    return s3d.assembly("oscilloscope_variable_variac", *parts)
