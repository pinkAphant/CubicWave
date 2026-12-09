"""Airtight painted_metal vacuum-seal stash canister seated at z=0 with chrome release button on lid."""
import sand3d as s3d

CANISTER = ("painted_metal", "#2A2E34")
CHROME = ("chrome", "#C0C8D0")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        # Lower rubber foot ring seated at z=0
        foot_ring = s3d.at(
            s3d.material(s3d.cylinder("canister_foot_ring", 96, 10), *RUBBER),
            z=0,
        )
        # Main cylindrical canister body (z=10..114)
        body = s3d.at(
            s3d.material(s3d.cylinder("canister_body", 96, 104), *CANISTER),
            z=10,
        )
        # Top lid rim (z=114..128)
        lid_rim = s3d.at(
            s3d.material(s3d.cylinder("canister_lid_rim", 96, 14), *CANISTER),
            z=114,
        )
        # Chrome release button on lid (z=128..144)
        button = s3d.at(
            s3d.material(s3d.cylinder("canister_release_button", 36, 16), *CHROME),
            z=128,
        )
        parts.extend([foot_ring, body, lid_rim, button])

    return s3d.assembly("stash_canister_vacuum", *parts)
