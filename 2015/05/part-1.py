#!/usr/bin/env python3

def is_word_nice(word):
    vowel_count = len([c for c in word if c in "aeiou"])
    double_count = len([c for (c, d) in zip(word, word[1::]) if c == d])

    return vowel_count >= 3 \
        and double_count >= 1 \
        and not (("ab" in word)
                 or ("cd" in word)
                 or ("pq" in word)
                 or ("xy" in word))


def run_test():
    test_words = [
        "ugknbfddgicrmopn",
        "aaa",
        "jchzalrnumimnmhp",
        "haegwjzuvuyypxyu",
        "dvszwmarrgswjxmb",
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


# run_test()
run_real()
