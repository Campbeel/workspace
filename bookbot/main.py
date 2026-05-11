
from stats import count_words, count_char,data
import sys

def get_book_text(path):
    with open(path, "r") as f:
        return f.read()



def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
    book = get_book_text(sys.argv[1])
    word_count = count_words(book)
    char_count = count_char(book)
    data(char_count, word_count)

    
main()
    