import re
from collections import Counter


def get_words(text):
    return re.findall(r"\b\w+\b", text.lower())


def count_specific_word(text, word):
    return get_words(text).count(word.lower())


def identify_most_common_word(text):
    words = get_words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    words = get_words(text)
    if not words:
        return 0
    return sum(len(w) for w in words) / len(words)


def count_paragraphs(text):
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    return len(paragraphs) if paragraphs else 1


def count_sentences(text):
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    return len(sentences) if sentences else 1


with open("news_article.txt", "r", encoding="utf-8") as file:
    article_text = file.read()

search_word = "apple"

print(
    f"The word '{search_word}' appears {count_specific_word(article_text, search_word)} times."
)
print(f"Most common word: {identify_most_common_word(article_text)}")
print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
print(f"Number of paragraphs: {count_paragraphs(article_text)}")
print(f"Number of sentences: {count_sentences(article_text)}")
