"""Split a bill, in whole cents, between people."""


def split_bill(total_cents, people):
    """One share per person, in cents, the larger shares first."""
    if people < 1:
        raise ValueError("people must be at least 1")
    if total_cents < 0:
        raise ValueError("total_cents must not be negative")
    share, left_over = divmod(total_cents, people)
    return [share + 1] * left_over + [share] * (people - left_over)
