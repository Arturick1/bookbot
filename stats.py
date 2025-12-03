def word_count(text):
    words = text.split()
    return len(words)

def letter_count(text):
    letters = {}
    lower = text.lower()

    for letter in lower:
        if letter not in letters:
            letters[letter] = 1

        else:
            letters[letter] += 1

    return letters