print("===============================================================")
print("*                  🧞 GENIE GUESSING GAME 🧞                  *")
print("===============================================================")

print("✨ Hello Human!")
print("🧞 I am a magical Genie.")
print("🔮 I can guess ANY number you are thinking of!")
print()

print("📌 First, give me the range of your number.")
low = int(input("🔹 Enter the Starting Number : "))
high = int(input("🔹 Enter the Ending Number   : "))

print("="*12)
print("🤔 Think of a number in your mind...")
print("🚫 Don't tell me the number!")
print("=" * 62)

ready = input("👉 Type YES when you are ready: ").upper()

if ready == "YES":

    print("🎮 Game Started!")
    print("Reply with:")
    print("   ✅ y = Yes, you guessed it")
    print("   ⬆️ h = My number is Higher")
    print("   ⬇️ l = My number is Lower")

    attempts = 0

    while low <= high:

        attempts += 1
        mid = (low + high) // 2

        print("\n" + "-" * 55)
        print(f"🤖 My Guess #{attempts}: {mid}")
        print("-" * 55)

        ans = input("👉 Your Answer (y / h / l): ").lower()

        if ans == "y":
            print("\n🎉🎉 HURRAY!! 🎉🎉")
            print(f"🥳 I guessed your number in {attempts} attempts.")
            print(f"🔮 Your number is {mid}.")
            print("🧞 Thanks for playing with the Genie!")
            break

        elif ans == "h":
            print("📈 Hmm... Your number is Higher!")
            low = mid + 1

        elif ans == "l":
            print("📉 Hmm... Your number is Lower!")
            high = mid - 1

        else:
            print("❌ Invalid Input!")
            print("👉 Please enter only y, h or l.")

    else:
        print("\n😅 Oops!")
        print("Your answers seem inconsistent.")
        print("Please play again and answer correctly.")

else:
    print("\n😔 You didn't type YES.")
    print("🧞 Come back whenever you're ready!")