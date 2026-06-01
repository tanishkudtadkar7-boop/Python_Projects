import random

general_questions = [
    {
        "question": "What is the capital of France?",
        "choices": ["1. Berlin", "2. Madrid", "3. Paris", "4. Rome"],
        "answer": "3"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "choices": ["1. Venus", "2. Mars", "3. Jupiter", "4. Saturn"],
        "answer": "2"
    },
    {
        "question": "How many continents are there on Earth?",
        "choices": ["1. 5", "2. 6", "3. 7", "4. 8"],
        "answer": "3"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "choices": ["1. Charles Dickens", "2. William Shakespeare", "3. Jane Austen", "4. Mark Twain"],
        "answer": "2"
    },
    {
        "question": "What is the largest mammal in the world?",
        "choices": ["1. African Elephant", "2. Blue Whale", "3. Giraffe", "4. Orca"],
        "answer": "2"
    },
    {
        "question": "Which country is famous for the Great Wall?",
        "choices": ["1. Japan", "2. India", "3. China", "4. Korea"],
        "answer": "3"
    },
    {
        "question": "What gas do plants absorb from the air?",
        "choices": ["1. Oxygen", "2. Hydrogen", "3. Carbon Dioxide", "4. Nitrogen"],
        "answer": "3"
    },
    {
        "question": "Which day is celebrated as International Earth Day?",
        "choices": ["1. April 22", "2. March 21", "3. June 5", "4. August 12"],
        "answer": "1"
    },
    {
        "question": "Which animal is known as the King of the Jungle?",
        "choices": ["1. Tiger", "2. Elephant", "3. Lion", "4. Leopard"],
        "answer": "3"
    },
    {
        "question": "What is the boiling point of water in Celsius?",
        "choices": ["1. 90°C", "2. 95°C", "3. 100°C", "4. 110°C"],
        "answer": "3"
    }
]

print("welcome to quiz game ")
print("you have to answer the questions to complete the game ")



playing = True

while playing:
  questions = random.choice(general_questions)
  print("\n"+questions['question'])
  for choice in questions['choices']:
    print(choice)

  user_input = input(("write your answer : "))

  if user_input == questions['answer']:
    print("you won")
    playing = False
    print("thankyou for playing")

  else:
    print("you losse")