import sys

from stats import word_count, letter_count, sorted_list

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path =  sys.argv[1]
    text = get_book_text(book_path)
    words = word_count(text)
    letters = letter_count(text)
    report = sorted_list(letters)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    for item in report:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")


def get_book_text(path):
    with open(path) as f:
        return f.read()
    

    

if __name__ == "__main__":
    main()