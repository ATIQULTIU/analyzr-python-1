# Analyzr - Simple Text Analyzer
# Run with: python analyzr.py

from collections import Counter


def analyze_text(text):
    lines = text.splitlines()
    words = text.split()
    characters = len(text)

    word_count = len(words)
    line_count = len(lines)

    word_frequency = Counter(word.lower().strip(".,!?"))
    most_common_word, frequency = word_frequency.most_common(1)[0]

    print("\n📊 ANALYSIS RESULT")
    print("-" * 30)
    print(f"Lines       : {line_count}")
    print(f"Words       : {word_count}")
    print(f"Characters  : {characters}")
    print(f"Top word    : '{most_common_word}' ({frequency} times)")


def main():
    print("=" * 40)
    print("🧪 WELCOME TO ANALYZR")
    print("=" * 40)
    print("Paste your text below.")
    print("Type 'END' on a new line to finish.\n")

    user_text = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        user_text.append(line)

    full_text = "\n".join(user_text)

    if full_text.strip() == "":
        print("❌ No text entered.")
    else:
        analyze_text(full_text)


if __name__ == "__main__":
    main()
