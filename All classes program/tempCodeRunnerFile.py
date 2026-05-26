# 10) Sum of values
s={"Name": "Sugam", "Age": 25, "Place": "Jungle", "Class": 10}

def ex10_sum_values(d: dict[str, int]) -> int:
    """Return the sum of all integer values in d."""
    # TODO: use sum
    return sum(v for v in d.values() if isinstance(v, int))
print(ex10_sum_values(s))