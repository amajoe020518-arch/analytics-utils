def mean(values: list[float]) -> float:
    if not values:
        raise ValueError("values cannot be empty")
    return round(sum(values) / len(values), 2)


def median(values: list[float]) -> float:
    if not values:
        raise ValueError("values cannot be empty")
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return float(ordered[mid])
    return round((ordered[mid - 1] + ordered[mid]) / 2, 2)
