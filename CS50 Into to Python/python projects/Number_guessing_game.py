import random

class GuessingGame:
    def __init__(self):
        self.secret_number = None
        self.attempts = 0
        self.max_attempts = None

    def choose_difficulty(self):
        print("\nChoose difficulty:")
        print("1. Easy (1–10, 5 attempts)")
        print("2. Medium (1–50, 7 attempts)")
        print("3. Hard (1–100, 10 attempts)")

        while True:
            choice = input("Enter choice (1/2/3): ")

            if choice == "1":
                self.secret_number = random.randint(1, 10)
                self.max_attempts = 5
                break
            elif choice == "2":
                self.secret_number = random.randint(1, 50)
                self.max_attempts = 7
                break
            elif choice == "3":
                self.secret_number = random.randint(1, 100)
                self.max_attempts = 10
                break
            else:
                print("Invalid choice. Try again.")

    def get_guess(self):
        while True:
            try:
                return int(input("Enter your guess: "))
            except ValueError:
                print("❌ Please enter a valid number.")

    def play(self):
        self.choose_difficulty()
        self.attempts = 0

        print("\n🎯 Game started!")

        while self.attempts < self.max_attempts:
            guess = self.get_guess()
            self.attempts += 1

            if guess < self.secret_number:
                print("Too low!")
            elif guess > self.secret_number:
                print("Too high!")
            else:
                print(f"\n🎉 You won in {self.attempts} attempts!")
                return

            remaining = self.max_attempts - self.attempts
            print(f"Attempts left: {remaining}")

        print(f"\n💥 Game over! The number was {self.secret_number}")

def main():
    print("🎮 Welcome to the Advanced Number Guessing Game!")

    while True:
        game = GuessingGame()
        game.play()

        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("👋 Thanks for playing!")
            break

if __name__ == "__main__":
    main()
