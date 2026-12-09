"""Stylized low-poly gold microphone music award statuette (240x240x440mm)."""
import sand3d as s3d

GLASS = ("glass", "#22262E")
BRASS = ("brass", "#E8C038")


def build():
    parts = []
    with s3d.facets(12):
        # Stepped glass base seated at z=0
        base_1 = s3d.at(s3d.material(s3d.cylinder("award_base_1", 240, 48), *GLASS), z=0)
        base_2 = s3d.at(s3d.material(s3d.cylinder("award_base_2", 180, 44), *GLASS), z=48)
        parts.extend([base_1, base_2])

        # Angled brass stem
        stem = s3d.at(s3d.material(s3d.cylinder("mic_stem", 28, 180), *BRASS), z=92, rx=-12)
        parts.append(stem)

        # Vintage pill-style broadcast microphone head
        mic_head = s3d.at(s3d.material(s3d.cylinder("mic_head", 110, 160), *BRASS), z=240, rx=-12)
        mic_crown = s3d.at(s3d.material(s3d.sphere("mic_crown", 110), *BRASS), z=330, rx=-12)
        parts.extend([mic_head, mic_crown])

    return s3d.assembly("ev_award_statuette_gold_mic_music_award", *parts)
