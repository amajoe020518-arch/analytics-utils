
def mean(values: list[float]) -> float:
    if not values:
        raise ValueError("values cannot be empty")
    return round(sum(values) / len(values), 2)
