#!/usr/bin/env python3

def contains_repeated_pair(word):
    if len(word) < 2:
        return False
    else:
        return word[:2] in word[2:] or contains_repeated_pair(word[1:])


def contains_xyx(word):
    try:
        return word[0] == word[2] or contains_xyx(word[1:])
    except IndexError:
        return False


def is_word_nice(word):
    return contains_repeated_pair(word) \
        and contains_xyx(word)


def run_test():
    test_words = [
        "qjhvhtzxzqqjkmpb",
        "xxyxx",
        "uurcxstgmygtbstg",
        "ieodomkazucvgmuy",
    ]
    for word in test_words:
        print(word, is_word_nice(word))


def run_real():
    with open('input') as f:
        lines = f.readlines()

    count = 0
    for line in lines:
        if is_word_nice(line.strip()):
            count += 1

    print(count)


#run_test()
run_real()
