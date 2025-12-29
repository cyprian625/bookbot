from stats import count_words, get_chars_dict, sorted_dictionary
def get_book_text(path_to_file):
        with open(path_to_file) as f:
                file_contents = f.read()
        return file_contents
def main():
        path_to_file = "books/frankenstein.txt"
        text = get_book_text(path_to_file)
        
        number_of_words = count_words(text)
        print(f"Found {number_of_words} total words")
        
        letter_count = get_chars_dict(text)

        sorted_chars = sorted_dictionary(letter_count)

        for item in sorted_chars:
            ch = item["char"]
            num = item["num"]
            if not ch.isalpha():
                continue
        print(f"{ch}: {num}")

main()
