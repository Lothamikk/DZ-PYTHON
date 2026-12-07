def analyze_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    words = []
    frequency = {}

    for line in lines:
        current_words = line.lower().split()

        for word in current_words:
            word = word.strip(".,!?;:-()[]{}\"'")
            if word:
                words.append(word)

                if word in frequency:
                    frequency[word] += 1
                else:
                    frequency[word] = 1

    if lines:
        longest_line = max(lines, key=lambda x: len(x.rstrip("\n"))).rstrip("\n")
    else:
        longest_line = ""

    result = {
        "lines": len(lines),
        "words": len(words),
        "unique_words": len(set(words)),
        "longest_line": longest_line,
        "frequency": frequency
    }

    return result


print(analyze_file("text.txt"))