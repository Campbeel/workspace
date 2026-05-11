def count_words(text):
    words = text.split()
    return len(words)

def count_char(text):
    text =text.lower()
    char_count = {}
    for char in text:
        if  not char.isalpha():
            continue

        if char in char_count :
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def  sort_on_value(d):
    return d[k]


def data(d, cant_char):
    d = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
    print( f"""============ BOOKBOT ============
    Analyzing book found at books/frankenstein.txt...
    ----------- Word Count ----------
    Found {cant_char} total words
    --------- Character Count -------""")
    for k in d:
        print(f" {k}: {d[k]}")


    
