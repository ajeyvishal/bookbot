def get_num_words(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        word_count = len(file_contents.split())
    return word_count

def character_count(book_text):
    lowercase_text = book_text.lower()
    character_counter = {}
    for character in lowercase_text:
        if character in character_counter:
            character_counter[character] += 1
        else:
            character_counter[character] = 1
    return character_counter

def sort_on(characters):
    return characters["num"]

def sorted_dict(character_dict):
    character_list = []
    for key, value in character_dict.items():
        character_list.append({"char": key, "num": value})
    
    
    character_list.sort(reverse=True, key= sort_on)
    return character_list
    