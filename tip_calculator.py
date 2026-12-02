"""Split a restaurant bill, including tip, between several people."""

DEFAULT_TIP_PERCENT = 10


def calculate_tip(bill, tip_percent=DEFAULT_TIP_PERCENT):
    return round(bill * tip_percent / 100, 2)


def split_bill(bill, people, tip_percent=DEFAULT_TIP_PERCENT):
    if people < 1:
        raise ValueError(f"At least one person has to pay, got {people}.")
    total = bill + calculate_tip(bill, tip_percent)
    return round(total / people, 2)


if __name__ == "__main__":
    print(split_bill(84.50, people=3))
