import random


def normalize_share(amount):
    value = round(amount, 2)
    return int(value) if value.is_integer() else value


def collect_guests():
    print("Enter the number of friends joining (including you):")
    raw_count = input()
    try:
        guest_count = int(raw_count)
    except ValueError:
        return []

    if guest_count <= 0:
        return []

    print("Enter the name of every friend (including you), each on a new line:")
    return [input().strip() for _ in range(guest_count)]


def split_bill(guests, total_bill, use_lucky):
    if use_lucky:
        lucky_person = random.choice(guests)
        print(f"{lucky_person} is the lucky one!")
        if len(guests) == 1:
            return {lucky_person: 0}
        per_person = normalize_share(total_bill / (len(guests) - 1))
        return {name: 0 if name == lucky_person else per_person for name in guests}

    print("No one is going to be lucky")
    per_person = normalize_share(total_bill / len(guests))
    return {name: per_person for name in guests}


def main():
    guests = collect_guests()
    if not guests:
        print("No one is joining for the party")
        return

    print("Enter the total amount:")
    total_bill = float(input())

    print('Do you want to use the "Who is lucky?" feature? Write Yes/No:')
    answer = input().strip()

    bill_map = split_bill(guests, total_bill, answer == "Yes")
    print(bill_map)


if __name__ == "__main__":
    main()
