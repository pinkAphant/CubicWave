"""spring_clamp_pair_4in — 115x86x32 mm pair of 4-inch nylon spring clamps.

Two side-by-side clamps (`plastic` #26282C jaws with `painted_metal` #E86424
pivoting jaw pads), lying flat, each 86 mm long, seated flush at z=0.
"""
import sand3d as s3d

NYLON = ("plastic", "#26282C")
PAD = ("painted_metal", "#E86424")


def _clamp(tag, x0):
    lower = s3d.at(s3d.material(s3d.box(f"clamp_{tag}_lower_jaw", 86, 34, 10), *NYLON),
                   x=x0 + 43, y=0, z=0)
    upper = s3d.at(s3d.material(s3d.box(f"clamp_{tag}_upper_jaw", 86, 34, 10), *NYLON),
                   x=x0 + 43, y=0, z=22)
    pad = s3d.at(s3d.material(s3d.box(f"clamp_{tag}_jaw_pad", 40, 26, 12), *PAD),
                 x=x0 + 61, y=0, z=10)
    return [lower, upper, pad]


def build():
    parts = []
    for tag, x0 in (("a", 0), ("b", 115)):
        parts += _clamp(tag, x0)
    return s3d.assembly("spring_clamp_pair_4in", *parts)
