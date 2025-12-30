import sys
from stats import count_words, get_chars_dict, sorted_dictionary
if len(sys.argv) != 2:
      print("Usage: python3 main.py <path_to_book>")
      sys.exit(1)
def get_book_text(path_to_file):
        with open(path_to_file) as f:
                file_contents = f.read()
        return file_contents
def main():
        print("============ BOOKBOT ============")

        path_to_file = sys.argv[1]
        text = get_book_text(path_to_file)
        print(f"Analyzing book found at {path_to_file}") 
        number_of_words = count_words(text)
        print("----------- Word Count ----------")
        print(f"Found {number_of_words} total words")

        letter_count = get_chars_dict(text)

        sorted_chars = sorted_dictionary(letter_count)
        print("--------- Character Count -------")
        for item in sorted_chars:
            ch = item["char"]
            num = item["num"]
            if not ch.isalpha():
                continue
            print(f"{ch}: {num}")
        print("============= END ===============")
main()

