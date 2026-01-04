import time
import random
import threading

concepts = ['Basic Addition', 'Basic Subtraction']  # concepts available for the test
print("Welcome to your math quiz!\n")  # begin test (\n makes new line)

ques_num_store = [
    '1', '2', '3', '4', '5', '6', '7', '8', '9', '10',
    '11', '12', '13', '14', '15', '16', '17', '18', '19', '20',
    '21', '22', '23', '24', '25', '26', '27', '28', '29', '30',
    '31', '32', '33', '34', '35', '36', '37', '38', '39', '40'
]  # number of problems in question dictionary

# addition problems
add_ques_store = {
    "1": "1+1",
    "2": "1+2",
    "3": "1+3",
    "4": "1+4",
    "5": "1+5",
    "6": "1+6",
    "7": "1+7",
    "8": "1+8",
    "9": "1+9",
    "10": "1+10",
    "11": "2+1",
    "12": "2+2",
    "13": "2+3",
    "14": "2+4",
    "15": "2+5",
    "16": "2+6",
    "17": "2+7",
    "18": "2+8",
    "19": "2+9",
    "20": "2+10",
    "21": "3+1",
    "22": "3+2",
    "23": "3+3",
    "24": "3+4",
    "25": "3+5",
    "26": "3+6",
    "27": "3+7",
    "28": "3+8",
    "29": "3+9",
    "30": "3+10",
    "31": "4+1",
    "32": "4+2",
    "33": "4+3",
    "34": "4+4",
    "35": "4+5",
    "36": "4+6",
    "37": "4+7",
    "38": "4+8",
    "39": "4+9",
    "40": "4+10",
}

# addition answer key
add_ans_store = {
    "1": "2",
    "2": "3",
    "3": "4",
    "4": "5",
    "5": "6",
    "6": "7",
    "7": "8",
    "8": "9",
    "9": "10",
    "10": "11",
    "11": "3",
    "12": "4",
    "13": "5",
    "14": "6",
    "15": "7",
    "16": "8",
    "17": "9",
    "18": "10",
    "19": "11",
    "20": "12",
    "21": "4",
    "22": "5",
    "23": "6",
    "24": "7",
    "25": "8",
    "26": "9",
    "27": "10",
    "28": "11",
    "29": "12",
    "30": "13",
    "31": "5",
    "32": "6",
    "33": "7",
    "34": "8",
    "35": "9",
    "36": "10",
    "37": "11",
    "38": "12",
    "39": "13",
    "40": "14",
}

# subtraction problems
sub_ques_store = {
    "1": "1-1",
    "2": "2-1",
    "3": "3-1",
    "4": "4-1",
    "5": "5-1",
    "6": "6-1",
    "7": "7-1",
    "8": "8-1",
    "9": "9-1",
    "10": "10-1",
    "11": "2-1",
    "12": "2-2",
    "13": "3-2",
    "14": "4-2",
    "15": "5-2",
    "16": "6-2",
    "17": "7-2",
    "18": "8-2",
    "19": "9-2",
    "20": "10-2",
    "21": "3-1",
    "22": "3-2",
    "23": "3-3",
    "24": "4-3",
    "25": "5-3",
    "26": "6-3",
    "27": "7-3",
    "28": "8-3",
    "29": "9-3",
    "30": "10-3",
    "31": "4-1",
    "32": "4-2",
    "33": "4-3",
    "34": "4-4",
    "35": "5-4",
    "36": "6-4",
    "37": "7-4",
    "38": "8-4",
    "39": "9-4",
    "40": "10-4",
}

# subtraction answer key
sub_ans_store = {
    "1": "0",
    "2": "1",
    "3": "2",
    "4": "3",
    "5": "4",
    "6": "5",
    "7": "6",
    "8": "7",
    "9": "8",
    "10": "9",
    "11": "1",
    "12": "0",
    "13": "1",
    "14": "2",
    "15": "3",
    "16": "4",
    "17": "5",
    "18": "6",
    "19": "7",
    "20": "8",
    "21": "2",
    "22": "1",
    "23": "0",
    "24": "1",
    "25": "2",
    "26": "3",
    "27": "4",
    "28": "5",
    "29": "6",
    "30": "7",
    "31": "3",
    "32": "2",
    "33": "1",
    "34": "0",
    "35": "1",
    "36": "2",
    "37": "3",
    "38": "4",
    "39": "5",
    "40": "6",
}

print("Here are the concepts available for you.")
for index, item in enumerate(concepts):
    print("\t", str(index + 1), " - ", item)

total_questions_count = 10


def performTest(concept):
    counter = 0
    right_ans_count = 0
    wrong_ans_count = 0
    get_random_num = True

    while counter < total_questions_count:
        if get_random_num:
            random_num = random.choice(ques_num_store)

            if concept == '1':
                random_num_ques = add_ques_store[random_num]
                random_num_ques_answer = add_ans_store[random_num]
            else:
                random_num_ques = sub_ques_store[random_num]
                random_num_ques_answer = sub_ans_store[random_num]

            print("\nQuestion", counter + 1, ": What is", random_num_ques)
            user_input = input("Answer: ")

            if not user_input.isnumeric():
                print("Enter a numeric value")
                get_random_num = False
            else:
                counter += 1
                get_random_num = True
                user_input = user_input.strip()

                if user_input == random_num_ques_answer:
                    print("Correct!")
                    right_ans_count += 1
                else:
                    print("Incorrect. The correct answer is", random_num_ques_answer)
                    wrong_ans_count += 1

    print("\n-------------------------------------")
    print("Your test has been completed.\n")
    print("\tRight answers count>", right_ans_count)
    print("\tWrong answers count>", wrong_ans_count)

    if right_ans_count >= total_questions_count - 2:
        print("\nCongratulations! You have passed the test 😀")
    if wrong_ans_count >= 7:
        print("\nYou could get more practice")
    print("-------------------------------------\n")


continue_test = True
while continue_test:
    concept = input("\nWhat concept would you like to practice? Enter 'x' to exit.\n> ")
    concept = concept.strip()

    match concept:
        case '1':
            print("You have selected 'Basic Addition'.")
            performTest(concept)
        case '2':
            print("You have selected 'Basic Subtraction'.")
            performTest(concept)
        case 'x':
            continue_test = False
            print("\nThank you very much for trying the test.\n")
            print("😀 " * 14)
            print("-----------------------------------------\n")
