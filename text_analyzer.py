def get_words(text):
    words = []

    for word in text.split():
        new_word = ""

        for i in word:
            if i.isalpha():
                new_word = new_word + i

        if new_word != "":
            words.append(new_word.lower())

    return words


def count_words(text):
    words = get_words(text)
    return len(words)


def count_characters(text):
    count = 0

    for i in text:
        if i.isalpha():
            count = count + 1

    return count


def find_longest_word(text):
    words = get_words(text)

    if len(words) == 0:
        return "", 0

    longest = words[0]

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest, len(longest)


def find_most_common_word(text):
    words = get_words(text)

    if len(words) == 0:
        return "", 0

    most_common = words[0]
    highest = 0

    for word in words:
        count = 0

        for i in words:
            if i == word:
                count = count + 1

        if count > highest:
            highest = count
            most_common = word

    return most_common, highest


def search_word(text, search):
    search = search.lower()
    words = get_words(text)

    count = 0

    for word in words:
        if word == search:
            count = count + 1

    lines = []
    text_lines = text.split("\n")

    line_number = 1

    for line in text_lines:
        line_words = get_words(line)

        for word in line_words:
            if word == search:
                if line_number not in lines:
                    lines.append(line_number)

        line_number = line_number + 1

    return count, lines
