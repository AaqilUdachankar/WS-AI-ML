def count_vowels(word):
    count = 0

    for letter in word:
        if letter.lower() in "aeiou":
            count = count + 1

    return count


text = input("Enter a word: ")

print("Total vowels:", count_vowels(text))