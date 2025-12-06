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

def sort_on(item):
    return item["num"]

def sorted_list(letters):
    chars = []

    # build list of dicts from the input mapping
    for letter, count in letters.items():
        if letter.isalpha():
            chars.append({"char": letter, "num": count})

    # sort the list by count, descending
    chars.sort(key=sort_on, reverse=True)
    return chars
