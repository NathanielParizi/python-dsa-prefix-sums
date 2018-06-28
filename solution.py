def count_subarrays(values, target):
    """Count contiguous subarrays with the target sum using prefix frequencies."""
    counts = {0: 1}
    total = answer = 0
    for value in values:
        total += value
        answer += counts.get(total - target, 0)
        counts[total] = counts.get(total, 0) + 1
    return answer
