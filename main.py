print("starting program")

def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    from stats import word_count
    from stats import letter_count
    words = word_count(text)
    letters = letter_count(text)
    print(f"Found {words} total words")
    print(letters)


def get_book_text(path):
    with open(path) as f:
        return f.read()
    

    



main()
