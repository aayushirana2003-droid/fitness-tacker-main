def show_menu():
    print("\n--- Fitness Tracker ---")
    print("1. Add Workout")
    print("2. View Workouts")
    print("3. Exit")

def add_workout(workouts):
    name = input("Enter workout name: ")
    duration = input("Enter duration (minutes): ")
    workouts.append({"name": name, "duration": duration})
    print("Workout added!")

def view_workouts(workouts):
    if not workouts:
        print("No workouts yet.")
    else:
        print("\nYour Workouts:")
        for w in workouts:
            print(f"- {w['name']} ({w['duration']} mins)")

def main():
    workouts = []
    
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_workout(workouts)
        elif choice == "2":
            view_workouts(workouts)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
