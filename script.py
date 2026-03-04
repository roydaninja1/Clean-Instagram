import os
import re

replacement = ""

patterns = [
    # "discover/chaining/",
    "clips/locations/%s/",
    # "clips/delete_draft/",
    # "discover/interest_grid/clips/",
    "clips/trends_media_feed/",
    # "discover/chaining_experience_feed/",
    # "discover/fetch_suggestion_details/",
    "feed/timeline",
    # "discover/direct_reshare_chaining_feed/",
    # "clips/draft_content/",
    "clips/discover/stream/",
    # "discover/add_interested_signals/",
    "clips/trend/",
    "clips/discover/",
    "discover/",
    # "discover/recommended_accounts_for_category/",
    "clips/audio_page_chain_clips/",
    # "clips/drafts/",
    "clips/ad_preview/",
    "clips/write_mid_card_seen_state/",
    "clips/preview_comments/",
    "feed/timeline/",
    "clips/keyword/",
    # "discover/ayml/",
    # "discover/chaining_experience_notification_ads/",
    "clips/write_mid_card_seen_state_v2/",
    # "discover/surface_with_su/",
    # "discover/explore_clips/",
    # "discover/topical_explore/",
    # "discover/chaining_experience_contextual_ads/",
    "clips/prompt_sticker_clips/",
    # "discover/chaining_dismiss/",
]

# Compile once, outside the loop — single pass replaces all patterns
combined_re = re.compile("|".join(re.escape(p) for p in patterns))

for dirpath, dirnames, filenames in os.walk("./apk"):
    for filename in filenames:
        if not filename.endswith(".smali"):
            continue
        filepath = os.path.join(dirpath, filename)
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        if not combined_re.search(content):  # fast early exit
            continue

        new_content = combined_re.sub(replacement, content)  # single pass

        if new_content != content:
            with open(filepath, "w", encoding="utf-8", errors="ignore") as fw:
                fw.write(new_content)
            print(f"Patched: {filepath}")

print("done")



