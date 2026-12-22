#!/usr/bin/env python3
import argparse
import sys

CONSONANTS = set("bcdfghjklmnpqrstvwxzBCDFGHJKLMNPQRSTVWXZ")
VOWELS = set("aeiouyåäöAEIOUYÅÄÖ")


def stjarnsprak(text: str) -> str:
    """Adds '*' between letters in each word: 'Star' -> 'S*t*a*r'."""
    words = text.split(" ")
    result = []
    for word in words:
        letters = [c for c in word if c in CONSONANTS or c in VOWELS]
        # Add separators only when the entire word consists of letters.
        if len(letters) == len(word) and len(word) > 1:
            result.append("*".join(word))
        else:
            result.append(word)
    return " ".join(result)


def visksprak(text: str) -> str:
    """Replaces every vowel with a space: 'kor' -> 'k r'."""
    return "".join(" " if c in VOWELS else c for c in text)


def rovarsprak(text: str) -> str:
    """Duplicates consonants with an 'o' between: 'kor' -> 'kokoror'."""
    return "".join(f"{c}o{c}" if c in CONSONANTS else c for c in text)


def svenskarovarsprak(text: str) -> str:
    """Translates text back from Robber Language to Swedish."""
    result = []
    i = 0
    while i < len(text):
        result.append(text[i])
        if (
            text[i] in CONSONANTS
            and i + 2 < len(text)
            and text[i + 1].lower() == "o"
            and text[i + 2].lower() == text[i].lower()
        ):
            i += 3
        else:
            i += 1
    return "".join(result)


def bebissprak(text: str) -> str:
    """Repeats the first syllable (through the first vowel) three times."""
    result = []
    for word in text.split():
        for i, c in enumerate(word):
            if c in VOWELS:
                result.append(word[: i + 1] * 3)
                break
        else:
            result.append(word)  # Keep words that have no vowels.
    return " ".join(result)


def allspraket(text: str) -> str:
    """Moves consonants before the first vowel to the end and adds 'all'."""
    result = []
    for word in text.split():
        for i, c in enumerate(word):
            if c in VOWELS:
                result.append(f"{word[i:]}{word[:i]}all")
                break
        else:
            result.append(f"{word}all")
    return " ".join(result)


def fikonspraket(text: str) -> str:
    """Splits after the first vowel, then adds 'fi' first and 'kon' last."""
    result = []
    for word in text.split():
        for i, c in enumerate(word):
            if c in VOWELS:
                result.append(f"fi{word[i + 1:]}{word[: i + 1]}kon")
                break
        else:
            result.append(f"fi{word}kon")
    return " ".join(result)


LANGUAGES = {
    "st": ("Star Language", stjarnsprak),
    "vi": ("Whisper Language", visksprak),
    "ro": ("Robber Language", rovarsprak),
    "sv": ("Swedish from Robber Language", svenskarovarsprak),
    "be": ("Baby Language", bebissprak),
    "al": ("All Language", allspraket),
    "fi": ("Fig Language", fikonspraket),
}


def main():
    parser = argparse.ArgumentParser(
        description="Translate text, files, or stdin into Swedish play languages."
    )
    parser.add_argument(
        "text",
        nargs="?",
        help="Text to translate (if neither --file nor a pipe is used).",
    )
    parser.add_argument(
        "-f", "--file", help="Path to a text file to translate."
    )
    parser.add_argument(
        "-l",
        "--lang",
        choices=LANGUAGES.keys(),
        required=True,
        help="Target language: st (star), vi (whisper), ro (robber), sv (from robber), be (baby), al (all), fi (fig).",
    )
    args = parser.parse_args()

    # Read input from a file, a direct argument, or stdin (pipe).
    if args.file:
        try:
            with open(args.file, encoding="utf-8") as f:
                input_text = f.read()
        except FileNotFoundError:
            sys.exit(f"Error: File '{args.file}' was not found.")
    elif args.text:
        input_text = args.text
    elif not sys.stdin.isatty():
        input_text = sys.stdin.read().strip()
    else:
        parser.error("Provide text, a file (--file), or piped input.")

    lang_name, func = LANGUAGES[args.lang]
    print(f"{lang_name}: {func(input_text)}")


if __name__ == "__main__":
    main()
