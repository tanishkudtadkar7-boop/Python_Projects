# Simple Dictionary App
dictionary = {
    'apple': 'A fruit that grows on trees and is typically red, green, or yellow.',
    'banana': 'A long, curved fruit with a yellow skin and soft, sweet flesh.',
    'cat': 'A small domesticated carnivorous mammal.'
}

def run_dictionary_app():
    while True:
        word = input("\nEnter a word to look up (or type 'exit' to quit): ").lower()

        if word == 'exit':
            print("Goodbye!")
            break

        # Using .get() for safe access if the word doesn't exist
        definition = dictionary.get(word, "Word not found.")
        print(f"Definition: {definition}")

run_dictionary_app()
