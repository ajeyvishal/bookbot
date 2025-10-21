import sys
from stats import get_num_words
from stats import character_count
from stats import sorted_dict

if len(sys.argv) != 2:
        print("Please enter a valid commenad.. ")
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

else:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}")
    print("----------- Word Count ----------")
    def main ():
        count = get_num_words(sys.argv[1])
        print(f"Found {count} total words")
        with open(sys.argv[1]) as f:
            book_text = f.read()
        character_dict = character_count(book_text)
    
        print("--------- Character Count -------")
        sorted_list = sorted_dict(character_dict)
        for item in sorted_list:
            if item['char'].isalpha() == False:
                continue
            else:
                print(f"{item['char']}: {item['num']}")



main()



