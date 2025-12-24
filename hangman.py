import random

WORDS = {
    "Programming": ["python", "coding", "function", "variable", "project"]
}

MAX_ATTEMPTS = 6

HANGMAN_STAGES = [
    """
     ------
     |    |
     |
     |
     |
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |
     |
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |    |
     |
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   /
     |
    ------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |
    ------
    """
]


def print_header():
    print("=" * 40)
    print("        🎮 HANGMAN GAME 🎮")
    print("=" * 40)


def choose_word():
    category = random.choice(list(WORDS.keys()))
    word = random.choice(WORDS[category])
    return word, category


def display_word(word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_hangman():
    word, category = choose_word()
    guessed_letters = set()
    attempts_left = MAX_ATTEMPTS

    print_header()
    print(f" Category : {category}")
    print(f" Attempts : {attempts_left}")
    print("-" * 40)

    while attempts_left > 0:
        print(HANGMAN_STAGES[MAX_ATTEMPTS - attempts_left])
        print(" Word :", display_word(word, guessed_letters))
        print("\n Guessed Letters :", " ".join(sorted(guessed_letters)) or "None")
        print(f" Attempts Left   : {attempts_left}")
        print("-" * 40)

        guess = input(" Enter a letter: ").lower().strip()

        if not guess.isalpha() or len(guess) != 1:
            print("\n ❗ Please enter a single valid letter.\n")
            continue

        if guess in guessed_letters:
            print("\n ⚠️ Letter already guessed.\n")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("\n ✅ Correct guess!\n")
        else:
            attempts_left -= 1
            print("\n ❌ Wrong guess!\n")

        if all(letter in guessed_letters for letter in word):
            print("\n 🎉 CONGRATULATIONS!")
            print(f" You guessed the word: {word}")
            break
    else:
        print(HANGMAN_STAGES[-1])
        print("\n 💀 GAME OVER")
        print(f" The word was: {word}")

    print("\n" + "=" * 40)
    replay = input(" Do you want to play again? (y/n): ").lower()
    if replay == "y":
        play_hangman()
    else:
        print("\n 👋 Thank you for playing!")


if __name__ == "__main__":
    play_hangman()