import re


def get_words(text):
    return re.findall(r"\b\w+\b", text.lower())


def count_specific_word(text, word):
    count = 0
    target = word.lower()
    for w in get_words(text):
        if w == target:
            count += 1
        else:
            pass
    return count


def identify_most_common_word(text):
    words = get_words(text)
    if not words:
        return None
    else:
        counts = {}
        for w in words:
            if w in counts:
                counts[w] += 1
            else:
                counts[w] = 1

        most_common = None
        highest = 0
        for w, c in counts.items():
            if c > highest:
                highest = c
                most_common = w
            else:
                pass
        return most_common


def calculate_average_word_length(text):
    words = get_words(text)
    if not words:
        return 0
    else:
        total_letters = 0
        for w in words:
            total_letters += len(w)
        return total_letters / len(words)


def count_paragraphs(text):
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    if paragraphs:
        return len(paragraphs)
    else:
        return 1


def count_sentences(text):
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    if sentences:
        return len(sentences)
    else:
        return 1


with open("news_article.txt", "r", encoding="utf-8") as file:
    article_text = file.read()

search_word = "apple"


results = [
    f"The word '{search_word}' appears {count_specific_word(article_text, search_word)} times.",
    f"Most common word: {identify_most_common_word(article_text)}",
    f"Average word length: {calculate_average_word_length(article_text):.2f}",
    f"Number of paragraphs: {count_paragraphs(article_text)}",
    f"Number of sentences: {count_sentences(article_text)}",
]

index = 0
while index < len(results):
    print(results[index])
    index += 1
