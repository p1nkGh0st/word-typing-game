import time
from random_word import RandomWords


def run_game():
    # 1. Initialize library (Word generator setup)
    r = RandomWords()

    wrong_words = []
    correct_count = 0
    TOTAL_ROUNDS = 5  # Total 5 rounds
    total_characters = 0  # Variable to track total typed characters

    print("=== English Word Typing Game ===")
    print("Press Enter when you are ready to start...")
    input()

    # 2. Start timer
    start_time = time.time()

    # 3. Main game loop (Fetch and type random words)
    for i in range(TOTAL_ROUNDS):
        word = r.get_random_word()

        # Fallback safety net in case the library fails to fetch a word
        if not word:
            word = "python"

        word = word.lower()  # Convert to lowercase for case-insensitivity

        print(f"\n[{i+1}/{TOTAL_ROUNDS}] Word: {word}")
        user_input = input("Input: ").strip().lower()

        # 2. Accumulate the length of user input
        total_characters += len(user_input)

        if user_input == word:
            print("✅ Correct!")
            correct_count += 1
        else:
            print("❌ Incorrect!")
            wrong_words.append(word)  # Add to incorrect words list

    # 4. End timer and calculate elapsed time
    end_time = time.time()
    total_time = end_time - start_time

    # 5. Calculate statistics (WPM and Accuracy)
    accuracy = (correct_count / TOTAL_ROUNDS) * 100

    # WPM = (Total Characters / 5) / (Total Time in Minutes)
    if total_time > 0:
        wpm = (total_characters / 5) / (total_time / 60)
    else:
        wpm = 0

    # Display final results
    print("\n========================")
    print("🎮 GAME OVER 🎮")
    print(f"Elapsed Time: {total_time:.2f} seconds")
    print(f"Typing Speed (WPM): {wpm:.1f}")
    print(f"Accuracy: {accuracy:.1f}%")
    print(f"Score: {correct_count} / {TOTAL_ROUNDS}")
    print(f"Incorrect Words: {wrong_words}")
    print("========================")

    # 4. Level-up Feature: Save incorrect words to a file
    if wrong_words:
        with open("wrong_words.txt", "w", encoding="utf-8") as file:
            file.write("=== ❌ Wrong Words Review Note ===\n")
            for w in wrong_words:
                file.write(f"- {w}\n")
        print(
            "📝 Incorrect words have been saved to 'wrong_words.txt'. Time to review!"
        )
    else:
        print("🎉 Perfect Game! No review note was created.")


if __name__ == "__main__":
    run_game()
