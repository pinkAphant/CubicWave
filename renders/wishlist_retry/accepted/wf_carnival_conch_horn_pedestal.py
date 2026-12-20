"""Ceremonial conch-shell horn on coral-stone pedestal."""
import sand3d as s3d

MARBLE = ("marble", "#E8E0D0")
CONCH = ("ceramic", "#F5A8B8")
CORAL = ("ceramic", "#D98274")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_base", 320, 60), *CORAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_column", 180, 520), *MARBLE), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column_cap", 240, 40), *CORAL), z=580))
        # Spiraled pink conch shell (overlapping segments to avoid coplanar faces)
        parts.append(s3d.at(s3d.material(s3d.sphere("conch_body", 220), *CONCH), z=620))
        parts.append(s3d.at(s3d.material(s3d.cone("conch_spike", 120, 260, d2=24), *CONCH), x=-40, z=660, ry=-25))
        parts.append(s3d.at(s3d.material(s3d.sphere("conch_spiral", 90), *CONCH), x=80, z=790))

    return s3d.assembly("wf_carnival_conch_horn_pedestal", *parts)
