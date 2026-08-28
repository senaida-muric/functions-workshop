def calculate_average_word_length(sentence):
        words = sentence.split()
        total_letters = 0

        for word in words:
             total_letters += len(word)

        average_word_length = total_letters / len(words)

        return average_word_length

def find_most_frequent_letter(sentence):
    letter_counts = {}

    for letter in sentence:
        if letter.isalpha():
            letter = letter.lower()

            if letter in letter_counts:
                letter_counts[letter] += 1
            else:
                letter_counts[letter] = 1

    most_frequent_letter = max(letter_counts, key=letter_counts.get)

    return most_frequent_letter


def print_sentence_report(sentence, most_frequent_letter, average_word_length ):
    print('-------')
    print("Sentence Report: ", sentence)
    print("Most frequent letter: ", most_frequent_letter)
    print("Average word length: ", average_word_length)

def main():
    sentence = input("Enter your sentence: ")

    most_frequent_letter = find_most_frequent_letter(sentence)
    average_word_length = calculate_average_word_length(sentence)

    print_sentence_report(
         sentence=sentence, 
         most_frequent_letter=most_frequent_letter,
         average_word_length=average_word_length
         )


if __name__ == '__main__':
    # if you run python sentence-statistics.py, then this is true
    main()
