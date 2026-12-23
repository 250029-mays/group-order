# Tests for rules.py
# Line format: (inputs, expected result),  # TC1

from rules import can_create, order_status

# can_create: (people, total_sar, expected result)
# The limit is 6 people: 6 is allowed and 7 is not.
LIMIT_CASES = [
    (6, 100, True),   # TC1
    (7, 100, False),  # TC2
    (2, 100, True),   # TC5
    (1, 100, False),  # TC6
]

# order_status: (total_sar, expected result)
# The minimum is 100 SAR: 99 is on hold and exactly 100 is ready.
SPECIAL_CASES = [
    (99, "on_hold"),  # TC3
    (100, "ready"),   # TC4
]


def run(name, function, cases):
    for case in cases:
        inputs = case[:-1]
        expected = case[-1]
        actual = function(*inputs)
        result = "PASS" if actual == expected else "FAIL"
        print(result, name, inputs, "expected:", expected, "actual:", actual)


run("can_create", can_create, LIMIT_CASES)
run("order_status", order_status, SPECIAL_CASES)
