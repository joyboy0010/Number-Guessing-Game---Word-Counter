import random
import string
from collections import Counter


def play_guessing_game():
    """Play a number guessing game and return the score."""
    secret_number = random.randint(1, 100)  # Pick once, before the loop
    max_attempts = 7
    attempts = 0
    score = 100

    print("\n--- NUMBER GUESSING GAME ---")
    print("I picked a number from 1 to 100.")
    print(f"You have {max_attempts} attempts. Each wrong guess costs 10 points.")

    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts} - Enter your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= guess <= 100:
            print("Enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess == secret_number:
            earned_score = max(10, score)
            print(f"Correct! The secret number was {secret_number}.")
            print(f"You guessed it in {attempts} valid attempt(s).")
            print(f"Your score: {earned_score}/100")
            return earned_score
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        score -= 10

    print(f"\nGame over! The secret number was {secret_number}.")
    print("Your score: 0/100")
    return 0


def count_words(path):
    """Read a UTF-8 text file and return its word-frequency Counter."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None
    except OSError as error:
        print(f"Could not read the file: {error}")
        return None

    # Remove punctuation, then split the cleaned text into words.
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    return Counter(words)


def show_word_count():
    print("\n--- WORD FREQUENCY COUNTER ---")
    path = input("Enter text file path (press Enter for sample.txt): ").strip()
    if not path:
        path = "sample.txt"

    counts = count_words(path)
    if counts is None:
        return

    total_words = sum(counts.values())
    unique_words = len(counts)

    print(f"\nTotal words : {total_words}")
    print(f"Unique words: {unique_words}")

    if not counts:
        print("The file is empty or contains no words.")
        return

    print("\nTop 10 most common words")
    print(f"{'WORD':<18}{'COUNT':>7}")
    print("-" * 25)
    for word, frequency in counts.most_common(10):
        print(f"{word:<18}{frequency:>7}")


def main():
    best_score = 0

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Play the guessing game")
        print("2. Count words in a text file")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            score = play_guessing_game()
            best_score = max(best_score, score)
            print(f"Best score so far: {best_score}/100")
        elif choice == "2":
            show_word_count()
        elif choice == "3":
            print(f"Thanks for playing! Best score: {best_score}/100")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
