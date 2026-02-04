def classify(query: str) -> dict:
    q = query.lower()

    if "order" in q or "status" in q:
        return {"allow_db": True, "allow_retrieval": False}

    if "policy" in q or "document" in q or "explain" in q:
        return {"allow_db": False, "allow_retrieval": True}

    return {"allow_db": False, "allow_retrieval": False}
