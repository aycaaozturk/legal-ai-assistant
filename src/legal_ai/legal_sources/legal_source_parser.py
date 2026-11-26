# to format the API output in a human readable form

def parse_search_results(api_response: dict) -> list[dict]:
    parsed_sources = []

    for item in api_response["results"]:
        source = {
            "source_type": "law",
            "law": item["jurabk"],
            "section": item["ref"],
            "ref_norm": item["ref_norm"],
            "title": item["heading"],
            "text": item["snippet"],
            "status": item["law_status"],
            "rank": item["rank"],
            "url": item["url"]
        }

        parsed_sources.append(source)

    return parsed_sources

def parse_norm(api_response: dict) -> dict:

    version = api_response.get("version", {})



    return {
        "source_type": "law",
        "law": api_response["law"],
        "section": api_response["ref"],
        "title": api_response["heading"],
        "text": api_response["text"],
        "status": api_response["status"],
        "active": api_response["active"],
        "text_status": api_response["text_status"],
        "valid_from": version.get("valid_from"),
        "valid_to": version.get("valid_to"),
        "source_name": api_response["source"]["name"],
        "source_url": api_response["source"]["url"],
        "upstream_url": api_response["source"]["upstream"],
        "retrieved_at": api_response["source"].get("retrieved"),
        "authoritative_source": api_response["authoritative_source"]

        #  "AFTER" : "BEFORE[]"
    }