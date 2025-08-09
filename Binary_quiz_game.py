import random
#for decimal to binary 
def decimal_to_binary():
    num = random.randint(1, 50)
    correct = format(num, 'b')  # convert to binary
    ans = input(f"Convert the following to binary: {num}\n").strip()
    if ans == correct:
        print("You're right!!")
        return 1
    else:
        print(f" Wrong! {correct} is the correct answer")
        return 0
#for binary to decimal
def binary_to_decimal():
    num = random.randint(1, 50)
    binary_str = format(num, 'b')
    ans = input(f"Convert the following to decimal: {binary_str}\n").strip()
    if ans == str(num):
        print("You're right!!")
        return 1
    else:
        print(f" Wrong! {num} is the correct answer")
        return 0
#main function
def main():
    print("\n***BINARY-DECIMAL QUIZ***")
    score = 0
    for i in range(10):  # 5 questions
        print(f"\nQuestion {i+1}:")
        if random.choice([True, False]):
            score += decimal_to_binary()
        else:
            score += binary_to_decimal()

    print("\nQuiz Finished!")
    print(f"Your Score: {score} / 10")

if __name__ == "__main__":
    main()
