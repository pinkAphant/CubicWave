"""Three-legged steel tripod-frame hookah seated at z=0 cradling a suspended glass sphere vase and brass purge valve."""
import sand3d as s3d

STEEL = ("steel", "#383D43")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    with s3d.facets(8):
        # Three splayed steel tripod legs at z=0
        for i, (lx, ly) in enumerate(((0, -140), (-121, 70), (121, 70))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 24, 320), *STEEL), x=lx, y=ly, z=0))

        # Central steel cradle ring at z=320
        parts.append(s3d.at(s3d.material(s3d.torus("cradle_ring", 220, 24), *STEEL), z=320))

        # Suspended glass sphere vase (d=220, z=344..564)
        parts.append(s3d.at(s3d.material(s3d.sphere("glass_vase", 220), *GLASS), z=344))

        # Brass purge valve on vase front (-Y)
        parts.append(s3d.at(s3d.material(s3d.cylinder("purge_valve", 28, 48), *BRASS), y=-100, z=444, rx=90))

        # Tall steel stem + brass bowl + hose port reaching z=780
        parts.append(s3d.at(s3d.material(s3d.cylinder("hookah_stem", 36, 240), *STEEL), z=540))
        parts.append(s3d.at(s3d.material(s3d.cone("brass_bowl", 36, 56, d2=76), *BRASS), z=724))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_port", 24, 60), *BRASS), x=18, z=620, ry=90))

    return s3d.assembly("hookah_tripod_stand", *parts)
