def sortWordsAlpha(sentece):
    words = sentece.split(" ")
    words_sorted = sorted(words)

    return " ".join(words_sorted)


print(sortWordsAlpha("machine learning is fun"))
