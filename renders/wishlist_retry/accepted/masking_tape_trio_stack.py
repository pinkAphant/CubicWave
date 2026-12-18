"""Three stacked beige fabric masking-tape rolls of graduated widths."""
import sand3d as s3d

TAPE = ("fabric", "#E4D4A8")


def build():
    parts = []
    with s3d.facets(8):
        for i, (w, h) in enumerate(((104, 28), (92, 28), (80, 32))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"masking_tape_roll_{i}", w, h), *TAPE), z=(0, 28, 56)[i]))

    return s3d.assembly("masking_tape_trio_stack", *parts)
