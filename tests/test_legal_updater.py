from src.legal_ai.legal_sources.legal_updater import (
    update_norm
)


# BGB § 650h currently exists in our local database.
# If the API version has not changed,
# update_norm() should perform no database write.
result = update_norm(
    law="BGB",
    reference="650h"
)


print("Status:", result["status"])