import random
import string

WORD_POOL = ("python", "java", "javascript", "php")
MAX_ATTEMPTS = 8


def render_word(secret, revealed):
    return "".join(ch if ch in revealed else "-" for ch in secret)


def validate_guess(guess, seen):
    if len(guess) != 1:
        return "You should input a single letter"
    if guess not in string.ascii_lowercase:
        return "Please enter a lowercase English letter"
    if guess in seen:
        return "You've already guessed this letter"
    return None


def play_round():
    secret = random.choice(WORD_POOL)
    secret_chars = set(secret)
    seen = set()
    attempts_left = MAX_ATTEMPTS
    print()

    while attempts_left > 0:
        masked = render_word(secret, seen)
        print(masked)
        guess = input("Input a letter: > ")

        error = validate_guess(guess, seen)
        if error is not None:
            print(error)
            print()
            continue

        seen.add(guess)

        if guess in secret_chars:
            if secret_chars.issubset(seen):
                print(f"You guessed the word {secret}!")
                print("You survived!")
                return
        else:
            print("That letter doesn't appear in the word")
            attempts_left -= 1

        if attempts_left == 0:
            print("You lost!")
            return
        print()


def main():
    print("HANGMAN")
    while True:
        command = input('Type "play" to play the game, "exit" to quit: > ')
        if command == "exit":
            break
        if command == "play":
            play_round()


if __name__ == "__main__":
    main()
