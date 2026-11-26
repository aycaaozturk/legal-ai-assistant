from src.legal_ai.legal_sources.legal_sync import (
    sync_law,
    sync_legal_corpus
)


def test_legal_sync():
    """
    Tests synchronization of a few norms
    from a single law.
    """

    summary = sync_law(
        law="BGB",
        max_norms=3
    )

    print("\n--- TEST RESULT ---")
    print(summary)


def test_legal_corpus_sync():
    """
    Tests synchronization of a few norms
    from every law in our legal corpus.
    """

    summary = sync_legal_corpus(
        max_norms_per_law=3
    )

    print("\n--- CORPUS TEST RESULT ---")
    print(summary)


def run_full_corpus_sync():
    """
    Synchronizes the complete legal corpus.

    No norm limit is used:
    BGB + BBauG + HGB are completely checked
    against the current API versions.
    """

    summary = sync_legal_corpus(
        max_norms_per_law=None
    )

    print("\n--- FULL CORPUS SYNC RESULT ---")
    print(summary)


if __name__ == "__main__":
    run_full_corpus_sync()