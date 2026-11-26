import logging

from src.legal_ai.legal_sources.nulegal_client import get_law
from src.legal_ai.legal_sources.legal_updater import update_norm


logger = logging.getLogger(__name__)


def sync_law(
    law: str,
    max_norms: int | None = None
) -> dict:
    """
    Synchronizes a law from the API with the local database.

    For every paragraph norm:
    - NEW       -> store it
    - UPDATED   -> store the new version
    - UNCHANGED -> do nothing

    Returns a summary of the synchronization.
    """

    # Get the law structure and its list of norms.
    law_data = get_law(law)

    norms = law_data["norms"]

    # Keep only actual paragraph norms.
    paragraph_norms = []

    for norm in norms:
        if norm["ref_kind"] == "para":
            paragraph_norms.append(norm)

    # Optionally limit the number of norms.
    # This is useful for testing before synchronizing
    # the complete law.
    if max_norms is None:
        selected_norms = paragraph_norms
    else:
        selected_norms = paragraph_norms[:max_norms]

    # Counters for the final summary.
    new_count = 0
    updated_count = 0
    unchanged_count = 0
    error_count = 0

    for norm_info in selected_norms:

        # Example:
        # "§ 650h" -> "650h"
        reference = (
            norm_info["ref"]
            .replace("§", "")
            .strip()
        )

        try:
            result = update_norm(
                law=law,
                reference=reference
            )

            status = result["status"]

            if status == "NEW":
                new_count += 1

            elif status == "UPDATED":
                updated_count += 1

            elif status == "UNCHANGED":
                unchanged_count += 1

        except Exception as error:

            error_count += 1

            print(
                f"ERROR while synchronizing "
                f"{law} {norm_info['ref']}: {error}"
            )

            logger.error(
                f"Error synchronizing "
                f"{law} {norm_info['ref']}: {error}"
            )

            # One failed norm should not stop
            # synchronization of the complete law.
            continue

    summary = {
        "law": law,
        "checked": len(selected_norms),
        "new": new_count,
        "updated": updated_count,
        "unchanged": unchanged_count,
        "errors": error_count
    }

    print("\n==============================")
    print("SYNC SUMMARY")
    print("==============================")
    print("Law:", law)
    print("Checked:", summary["checked"])
    print("New:", summary["new"])
    print("Updated:", summary["updated"])
    print("Unchanged:", summary["unchanged"])
    print("Errors:", summary["errors"])

    logger.info(
        f"Sync completed | "
        f"law={law} | "
        f"checked={summary['checked']} | "
        f"new={summary['new']} | "
        f"updated={summary['updated']} | "
        f"unchanged={summary['unchanged']} | "
        f"errors={summary['errors']}"
    )

    return summary


def sync_legal_corpus(
    laws: list[str] | None = None,
    max_norms_per_law: int | None = None
) -> dict:
    """
    Synchronizes multiple laws with the local database.

    By default, the legal corpus consists of:
    - BGB
    - BBauG
    - HGB

    Each law is synchronized using sync_law().

    max_norms_per_law can be used during testing
    to avoid checking the complete corpus.
    """

    # Default legal corpus used by our application.
    if laws is None:
        laws = [
            "BGB",
            "BBauG",
            "HGB"
        ]

    # Store the individual summary for every law.
    law_summaries = []

    # Counters for the complete corpus.
    total_checked = 0
    total_new = 0
    total_updated = 0
    total_unchanged = 0
    total_errors = 0

    for law in laws:

        print("\n################################")
        print(f"SYNCHRONIZING {law}")
        print("################################")

        try:
            summary = sync_law(
                law=law,
                max_norms=max_norms_per_law
            )

            law_summaries.append(summary)

            # Add this law's results to the corpus totals.
            total_checked += summary["checked"]
            total_new += summary["new"]
            total_updated += summary["updated"]
            total_unchanged += summary["unchanged"]
            total_errors += summary["errors"]

        except Exception as error:

            # This handles an error that prevents an entire law
            # from being synchronized, for example if get_law()
            # itself fails.
            print(
                f"ERROR while synchronizing complete law "
                f"{law}: {error}"
            )

            logger.error(
                f"Complete law sync failed | "
                f"law={law} | error={error}"
            )

            total_errors += 1

            law_summaries.append({
                "law": law,
                "checked": 0,
                "new": 0,
                "updated": 0,
                "unchanged": 0,
                "errors": 1
            })

    corpus_summary = {
        "laws": law_summaries,
        "total": {
            "checked": total_checked,
            "new": total_new,
            "updated": total_updated,
            "unchanged": total_unchanged,
            "errors": total_errors
        }
    }

    print("\n================================")
    print("LEGAL CORPUS SYNC SUMMARY")
    print("================================")

    for summary in law_summaries:
        print(
            f"{summary['law']}: "
            f"checked={summary['checked']}, "
            f"new={summary['new']}, "
            f"updated={summary['updated']}, "
            f"unchanged={summary['unchanged']}, "
            f"errors={summary['errors']}"
        )

    print("--------------------------------")
    print("TOTAL")
    print("Checked:", total_checked)
    print("New:", total_new)
    print("Updated:", total_updated)
    print("Unchanged:", total_unchanged)
    print("Errors:", total_errors)

    logger.info(
        f"Corpus sync completed | "
        f"checked={total_checked} | "
        f"new={total_new} | "
        f"updated={total_updated} | "
        f"unchanged={total_unchanged} | "
        f"errors={total_errors}"
    )

    return corpus_summary