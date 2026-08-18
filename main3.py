import text_analyzer

file_ok = True

try:
    file = open("article.txt", "r")
    text = file.read()
    file.close()

    if text.strip() == "":
        print("Error: The file is empty.")
        file_ok = False

except FileNotFoundError:
    print("Error: article.txt could not be found.")
    file_ok = False


if file_ok:

    while True:
        print()
        print("===== TEXT ANALYZER =====")
        print("1. Count Words")
        print("2. Count Characters")
        print("3. Find Longest Word")
        print("4. Find Most Common Word")
        print("5. Search for a Word")
        print("6. Generate Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            total = text_analyzer.count_words(text)
            print("Total words:", total)

        elif choice == "2":
            total = text_analyzer.count_characters(text)
            print("Alphabetic characters:", total)

        elif choice == "3":
            word, length = text_analyzer.find_longest_word(text)
            print("Longest word:", word)
            print("Length:", length)

        elif choice == "4":
            word, amount = text_analyzer.find_most_common_word(text)
            print("Most common word:", word)
            print("Occurrences:", amount)

        elif choice == "5":
            search = input("Enter a word to search for: ")

            if search.strip() == "":
                print("Error: Search term cannot be empty.")

            else:
                count, lines = text_analyzer.search_word(text, search)

                print("Occurrences:", count)

                if len(lines) == 0:
                    print("The word was not found.")
                else:
                    print("Lines:", lines)

        elif choice == "6":
            words = text_analyzer.count_words(text)
            characters = text_analyzer.count_characters(text)
            longest, longest_length = text_analyzer.find_longest_word(text)
            common, common_amount = text_analyzer.find_most_common_word(text)

            report = open("analysis_report.txt", "w")

            report.write("===== TEXT ANALYSIS REPORT =====\n")
            report.write("Total words: " + str(words) + "\n")
            report.write("Alphabetic characters: " + str(characters) + "\n")
            report.write("Longest word: " + longest + "\n")
            report.write("Longest word length: " + str(longest_length) + "\n")
            report.write("Most common word: " + common + "\n")
            report.write("Most common word occurrences: " + str(common_amount) + "\n")

            report.close()

            print("Report created successfully.")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")