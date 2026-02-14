print("Potential Tracker starting...\n")

plan = float(input("How many hours did you plan to study today? "))
study_time = float(input("How many hours did you actually study? "))
focus = int(input("Focus score (0-10): "))

distraction = input("Biggest distraction today: ")
hard_topic = input("Which topic was difficult? ")
mood = input("Mood today: ")

honesty = input("Did you really try your best? (yes/no): ")

print("\n----- DAILY RESULT -----")

if study_time >= plan and focus >= 7 and honesty.lower() == "yes":
    print("Excellent. Strong day.")
else:
    print("Not bad, but you can improve tomorrow.")

print("\nKeep going.")
