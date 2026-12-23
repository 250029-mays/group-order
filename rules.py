# Group Order: the rules of a group order

MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_TOTAL_SAR = 100


def can_create(people, total_sar):
    """Return True if the order can be created, or False if it cannot."""
    if people < MIN_PEOPLE:
        return False
    if people > MAX_PEOPLE:
        return False
    if total_sar < MIN_TOTAL_SAR:
        return False
    return True


def order_status(total_sar):
    """Return "ready" if the total reaches the minimum, or "on_hold" if not."""
    if total_sar >= MIN_TOTAL_SAR:
        return "ready"
    return "on_hold"
