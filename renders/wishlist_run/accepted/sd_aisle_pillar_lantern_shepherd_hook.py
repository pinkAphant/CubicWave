"""Wedding aisle shepherd's hook with curved iron hook, brass lantern, and pink bow."""
import sand3d as s3d

PAINTED = ("painted_metal", "#EAE6DE")
IRON = ("steel", "#2E3238")
BRASS = ("brass", "#C99A3B")
GLOW = ("light", "#FFD078")
FABRIC = ("fabric", "#F4C8D4")

H = 1380


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_disk_base", 340, 44), *PAINTED), z=0)
        parts.append(base)

    # Main vertical post (z=44..1380)
    post = s3d.at(s3d.material(s3d.box("shepherd_post", 36, 36, H - 44), *PAINTED), z=44)
    parts.append(post)

    # Curved iron hook arm at top (z=1340..1380)
    hook_arm = s3d.at(s3d.material(s3d.box("curved_hook_arm", 220, 28, 28), *IRON), x=100, z=1352)
    hook_tip = s3d.at(s3d.material(s3d.box("hook_curl_tip", 28, 28, 60), *IRON), x=200, z=1320)
    parts.extend([hook_arm, hook_tip])

    # Hanging brass glass lantern (z=1020..1220)
    chain = s3d.at(s3d.material(s3d.box("lantern_chain", 12, 12, 132), *IRON), x=180, z=1220)
    cap = s3d.at(s3d.material(s3d.box("lantern_cap", 110, 110, 24), *BRASS), x=180, z=1196)
    glass = s3d.at(s3d.material(s3d.box("lantern_glass", 76, 76, 120), *GLOW), x=180, z=1076)
    bot = s3d.at(s3d.material(s3d.box("lantern_base", 100, 100, 20), *BRASS), x=180, z=1056)
    parts.extend([chain, cap, glass, bot])

    # Fabric bow on post
    bow_l = s3d.at(s3d.material(s3d.box("fabric_bow_left", 48, 24, 48), *FABRIC), x=-34, z=1260)
    bow_r = s3d.at(s3d.material(s3d.box("fabric_bow_right", 48, 24, 48), *FABRIC), x=34, z=1260)
    parts.extend([bow_l, bow_r])

    return s3d.assembly("sd_aisle_pillar_lantern_shepherd_hook", *parts)
