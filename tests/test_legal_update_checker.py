from src.legal_ai.legal_sources.legal_update_checker import (
    check_norm_update
)


result = check_norm_update(
    law="BGB",
    reference="650h"
)


print("Law:", result["law"])
print("Section:", result["section"])
print("Update status:", result["status"])