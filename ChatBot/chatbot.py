BOT_NAME = "DICT_Bot"
CREATED_YEAR = 2020


def introduce_bot(name, year):
    print(f"Hello! My name is {name}.")
    print(f"I was created in {year}.")


def ask_user_name():
    print("Please, remind me your name.")
    user_name = input()
    print(f"What a great name you have, {user_name}!")


def predict_age():
    print("Let me guess your age.")
    print("Enter remainders of dividing your age by 3, 5 and 7.")
    r3, r5, r7 = int(input()), int(input()), int(input())
    calculated_age = (r3 * 70 + r5 * 21 + r7 * 15) % 105
    print(f"Your age is {calculated_age}; that's a good time to start programming!")


def count_up():
    print("Now I will prove to you that I can count to any number you want.")
    limit = int(input())
    current = 0
    while current <= limit:
        print(f"{current} !")
        current += 1


def run_quiz():
    print("Let's test your programming knowledge.")
    question = [
        "Why do we use methods?",
        "1. To repeat a statement multiple times.",
        "2. To decompose a program into several small subroutines.",
        "3. To determine the execution time of a program.",
        "4. To interrupt the execution of a program.",
    ]
    for line in question:
        print(line)

    while input() != "2":
        print("Please, try again.")

    print("Completed, have a nice day!")
    print("Congratulations, have a nice day!")


def main():
    introduce_bot(BOT_NAME, CREATED_YEAR)
    ask_user_name()
    predict_age()
    count_up()
    run_quiz()


if __name__ == "__main__":
    main()
