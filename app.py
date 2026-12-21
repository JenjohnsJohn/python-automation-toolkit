def pending(jobs, completed):
    """Return unique, unfinished keys without mutating either input."""
    if isinstance(jobs, str) or isinstance(completed, str):
        raise TypeError("expected iterables of job keys")
    seen = set(completed)
    result = []
    for key in jobs:
        if not isinstance(key, str) or not key.strip():
            raise ValueError("invalid job key")
        if key not in seen:
            result.append(key)
            seen.add(key)
    return result
