def verify(answer: str) -> dict:
    grounded = "source:" in answer.lower()
    return {
        "grounded": grounded,
        "warning": None if grounded else "Answer may be ungrounded"
    }
