"""ss_container_half: 3000 x 1500 x 1500 logistics pod, 380 kg dynamic prop.

Cheap-detail build: the chalk body runs x -1460..1460, split in X by a
full-thickness crimson vertical band (x -100..100) and closed by two slate end
caps (40 thick, x +-1460..1500), so each chalk segment is 1360 long. The only
cuts kept are the two forklift slots (360 x 1600 x 120 at x=+-1280, z 220..340,
through in Y, reaching the cap faces); all rib grooves are dropped. Box
collider mode comes from the queue.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
CRIMSON = ("painted_metal", "#B81D24")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "container_body",
    "mass_kg": {"container_body": 380.0},
    "root_extras": {
        "propRole": "logistics_pod",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    body = s3d.material(
        s3d.at(s3d.box("container_body", 1360, 1500, 1500), x=-780), *CHALK, roughness=0.9
    )
    body = s3d.cut(body, s3d.at(s3d.box("fork_slot", 362, 1600, 120), x=-1281, z=220))

    body_b = s3d.material(
        s3d.at(s3d.box("container_body_b", 1360, 1500, 1500), x=780), *CHALK, roughness=0.9
    )
    body_b = s3d.cut(body_b, s3d.at(s3d.box("fork_slot_b", 362, 1600, 120), x=1281, z=220))

    band = s3d.material(s3d.box("container_band", 200, 1500, 1500), *CRIMSON)

    caps = s3d.material(
        s3d.at(s3d.box("container_caps", 40, 1500, 1500), x=-1480), *SLATE
    )
    caps = s3d.join(
        caps, s3d.material(s3d.at(s3d.box("cap", 40, 1500, 1500), x=1480), *SLATE)
    )

    return s3d.assembly("ss_container_half", body, band, body_b, caps)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_container_half_3x1.5.glb")
