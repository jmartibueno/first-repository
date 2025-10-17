import random
def roll_dice():
    try:
        num_dice = int(input("how many dice will you roll:"))
        num_sides = int(input("how many sides for each:"))

        if num_dice <= 0 or num_sides <= 0:
            print("please enter a valid (positive) number")

        results =[]
        for _ in range(num_dice):
            result = random.randint(1,num_sides)
            results.append(result)

        print(f"you rolled {num_dice} with {num_sides} sides:")
        for i, result in enumerate(results,1):
                    print(f"Die {i}; {result}")

    except ValueError:
      print("please enter valid numbers")

def main():
  while True:
    print("dice rolling simulator")
    roll_dice()

    again = input("do you want to roll again? (y/n)").lower()
    if again != 'y':
      print("bye!")
      break


if __name__ == "__main__":
  main()
