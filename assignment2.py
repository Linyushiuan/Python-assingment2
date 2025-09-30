# author: Yu-Shiuan Lin

from data import countries_and_capitals, capitals
import re  # "re" is imported to utilize regular expressions for validating the filename pattern.


def write_countries_capitals_to_file(filename):
    """
    :param filename:

    The filename is first validated by using a regular expression. Valid filenames must follow these rules:
        Must contain only letters or digits.
        Must be of length 1-8 characters, plus a “.txt” file extension. For example,
        these are all valid filenames:
            a.txt
            5x.txt
            AbcE123z.txt

    This function use "re" module to match the given filename with the pattern that meet the rules.

    :return: a file of countries and capitals
    """
    pattern = r'[a-zA-Z0-9]{1,8}\.txt$'

    while not re.match(pattern, filename):
        filename = input("Invalid filename. Please enter a filename again: ")

    else:
        file = open(filename, "w")
        for country, capital in countries_and_capitals:
            file.write(f'The capital of {country} is {capital}. \n')
        file.close()


def save_capitals():
    """
    vowel_vowel_vowel.txt: search the capital that contain three continuous vowel(a,e,i,o,u)
    cons_cons_cons.txt: search the capital that contain three cons except for vowel, space, digit characters
    i_before_e.txt: search the capital that contain "i" somewhere before "e"
    a_a.txt: search the capital that start with "a", and end with "a"
    end_with_vowel: search the capital that end with a vowel
    weird.txt: search the capital that contains apostrophe, space, or x
    not_start.txt: search the capital that does not start with a-e, l-p, or s
    :return: None
    """
    capitals_pattern_tuple = [
        ("vowel_vowel_vowel.txt", r"[aeiouAEIOU]{3}"),
        ("cons_cons_cons.txt",  r"[^aeiouAEIOU\s\d\'\-]{3}"),
        ("i_before_e.txt", r"i.*e"),
        ("a_a.txt", r"^a.*a$"),
        ("end_with_vowel.txt", r"[aeiouAEIOU]$"),
        ("weird.txt", r"['\sx]"),
        ("not_start.txt", r"^[^a-el-ps]+")
    ]

    for file, pattern in capitals_pattern_tuple:
        file = open(file, "w")
        for capital in capitals:
            if re.search(pattern, capital, re.IGNORECASE):
                file.write(f"{capital.lower()} \n")
    return None
