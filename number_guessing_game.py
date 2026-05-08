import random
import time

print("=" * 50)
print("🎮✨ WELCOME TO THE NUMBER GUESSING GAME ✨🎮")
print("=" * 50)

print("\n🤖 I am thinking of a number between 1 and 100...")
time.sleep(1)

secret_number = random.randint(1, 100)
attempts = 0

while True:
    print("\n" + "-" * 40)

    guess = int(input("🔢 Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("📉 Too low! Try a bigger number.")

    elif guess > secret_number:
        print("📈 Too high! Try a smaller number.")

    else:
        print("\n🎉🎉 CONGRATULATIONS 🎉🎉")
        print(f"✅ You guessed the number: {secret_number}")
        print(f"🏆 Total attempts: {attempts}")
        print("💖 Thanks for playing!")
        print("=" * 50)
        break
        
