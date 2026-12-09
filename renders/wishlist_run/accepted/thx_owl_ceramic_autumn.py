"""Speckled terracotta barn owl figurine seated at z=0."""
import sand3d as s3d

TERRA = ("ceramic", "#b45309")
CREAM = ("ceramic", "#faf7f2")
EYE = ("ceramic", "#1f2933")


def build():
    parts = []
    with s3d.facets(8):
        # Plump glazed terracotta body seated at z=0
        body = s3d.at(s3d.material(s3d.sphere("owl_body", 118), *TERRA), z=0)
        parts.append(body)

        # Heart-shaped cream facial disc
        disc = s3d.at(s3d.material(s3d.sphere("facial_disc", 82), *CREAM), y=-42, z=92)
        parts.append(disc)

        # Twin carved wing feathers
        for side in (-1, 1):
            wing = s3d.at(
                s3d.material(s3d.box(f"wing_{side}", 22, 68, 96), *TERRA),
                x=side * 48,
                y=8,
                z=24,
            )
            parts.append(wing)

        # Eyes and beak
        for side in (-1, 1):
            eye = s3d.at(
                s3d.material(s3d.sphere(f"eye_{side}", 16), *EYE),
                x=side * 18,
                y=-76,
                z=132,
            )
            parts.append(eye)

        beak = s3d.at(s3d.material(s3d.wedge("beak", 16, 18, 22), *TERRA), y=-82, z=118)
        parts.append(beak)

    return s3d.assembly("thx_owl_ceramic_autumn", *parts)
