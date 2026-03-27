def add_word(dictionary):
    word = input("Enter a word on English: ").lower()

    if word in dictionary:
        print("You entered this word already.")
        return

    translation = input("Enter french translation: ").lower()
    dictionary[word] = translation
    print("Word added!")


def delete_word(dictionary):
    word = input("Enter a word to delete: ").lower()

    if word in dictionary:
        del dictionary[word]
        print("Word deleted!")
    else:
        print("Word not found!")


def find_word(dictionary):
    word = input("Enter a word for search:  ").lower()

    if word in dictionary:
        print(f"Translation: {dictionary[word]}")
    else:
        print("Word not found!")


def update_word(dictionary):
    word = input("Enter a word for change: ").lower()

    if word in dictionary:
        new_translation = input("Enter new translation: ").lower()
        dictionary[word] = new_translation
        print("Translation updated!")
    else:
        print("Word not found!")


def show_dictionary(dictionary):
    if not dictionary:
        print("Dictionary is empty!")
        return

    print("\nThe entire dictionary:")
    for word, translation in dictionary.items():
        print(f"{word} -> {translation}")


def menu():
    dictionary = {}

    while True:
        print("\nENG-FRENCH DICTIONARY")
        print("1. Add word")
        print("2. Delete word")
        print("3. Find translation")
        print("4. Change translation")
        print("5. Show all words")
        print("0. Exit")

        choice = input("Choose your action: ")

        if choice == "1":
            add_word(dictionary)
        elif choice == "2":
            delete_word(dictionary)
        elif choice == "3":
            find_word(dictionary)
        elif choice == "4":
            update_word(dictionary)
        elif choice == "5":
            show_dictionary(dictionary)
        elif choice == "0":
            print("Bye bye!")
            break
        else:
            print("Wrong choice!")


if __name__ == "__main__":
    menu()