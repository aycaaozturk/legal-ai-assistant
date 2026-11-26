from src.legal_ai.legal_sources.nulegal_client import request_with_retry


try:
    result = request_with_retry(
        url="https://recht.nulegal.eu/v1/law/BGB",
        retries=2,
        timeout=0.0001
    )

    print("Request succeeded unexpectedly:")
    print(result)

except Exception as error:
    print("\nFinal error after retries:")
    print(error)