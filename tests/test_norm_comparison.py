from src.legal_ai.legal_sources.legal_update_checker import (
    compare_norm_versions
)

from src.legal_ai.database.legal_repository import (
    create_content_hash
)


# --------------------------------------------------
# TEST 1: NEW
# --------------------------------------------------

api_norm_new = {
    "text": "This is a new legal norm."
}

result_new = compare_norm_versions(
    local_norm=None,
    api_norm=api_norm_new
)

print("NEW test:", result_new)


# --------------------------------------------------
# TEST 2: UNCHANGED
# --------------------------------------------------

same_text = "The legal text has not changed."

local_norm_unchanged = {
    "content_hash": create_content_hash(same_text)
}

api_norm_unchanged = {
    "text": same_text
}

result_unchanged = compare_norm_versions(
    local_norm=local_norm_unchanged,
    api_norm=api_norm_unchanged
)

print("UNCHANGED test:", result_unchanged)


# --------------------------------------------------
# TEST 3: UPDATED
# --------------------------------------------------

old_text = "Old version of the legal norm."
new_text = "New version of the legal norm."

local_norm_updated = {
    "content_hash": create_content_hash(old_text)
}

api_norm_updated = {
    "text": new_text
}

result_updated = compare_norm_versions(
    local_norm=local_norm_updated,
    api_norm=api_norm_updated
)

print("UPDATED test:", result_updated)