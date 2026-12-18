"""Clear screw-top jar packed with wire nuts and crowned by black electrical tape."""
import sand3d as s3d

GLASS = ("glass", "#E6F4FA")
BLACK = ("rubber", "#222428")
NUT_MATS = [("plastic", "#D42626"), ("plastic", "#E8C22E"), ("plastic", "#2666C8")]


def build():
    with s3d.facets(12):
        jar = s3d.at(s3d.cylinder("clear_jar", 84, 82), z=0)
        jar = s3d.shell(jar, 4, open="+Z")
        parts = [s3d.material(jar, *GLASS)]
        for i, mat in enumerate(NUT_MATS):
            parts.append(s3d.material(s3d.at(s3d.cone(f"wire_nut_{i}", 22, 34, d2=8), x=(i - 1) * 20, z=4), *mat))
        tape = s3d.at(s3d.tube("electrical_tape_roll", 92, 48, 36), z=82)
        parts.append(s3d.material(tape, *BLACK))
    return s3d.assembly("electrical_tape_wirenut_jar", *parts)
