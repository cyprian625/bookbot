def sort_on(items):
	return items["num"]

def sorted_dictionary(d):
    sorted_d = []  
    for char, count in d.items():
        small_dict = {
            "char": char,
            "num": count
        }
        sorted_d.append(small_dict)
        
    sorted_d.sort(reverse=True, key=sort_on)
    return sorted_d

def count_words(file_contents):
        words_list = file_contents.split()
        return len(words_list)

def get_chars_dict(file_contents):
	file_contents = file_contents.lower()
	d = {}
	for i in file_contents:
		d[i] = d.get(i,0)+1
	return d
