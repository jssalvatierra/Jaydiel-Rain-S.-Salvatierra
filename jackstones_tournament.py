#JAYDIEL RAIN S. SALVATIERRA
scores = []

for i in range(5):
    score = int(input(f"Enter Score {i+1}: "))
    while score < 0 or score > 10:
        score = int(input("Invalid score! Enter a score from 0 to 10: "))
    scores.append(score)

original = scores.copy()

print(f"Original Scores {scores}")
print("Backup successfully created.")

choice = 0

while choice != 12:
    print("===== JACKSTONES SCORE MENU SPECIFICATIONS=====")
    print("1. Display Scores")
    print("2. Add Score")
    print("3. Insert Score")
    print("4. Remove Score")
    print("5. Remove Last Score")
    print("6. Search Score")
    print("7. Generate Statistics")
    print("8. Sort Scores")
    print("9. Reverse Scores")
    print("10. Clear Scores")
    print("11. Restore Original Scores")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(f"Current Scores {scores}")

    elif choice == 2:
        score = int(input("Enter score to add: "))
        while score < 0 or score > 10:
            score = int(input("Invalid score! Enter a score from 0 to 10: "))
        scores.append(score)
        print(f"Updated Scores {scores}")

    elif choice == 3:
        score = int(input("Enter score to insert: "))
        while score < 0 or score > 10:
            score = int(input("Invalid score! Enter a score from 0 to 10: "))

        index = int(input("Enter score you want to index: "))
        if index > -1 and index <= len(scores):
            scores.insert(index, score)
            print("Updated Scores:", scores)
        else:
            print("Invalid index.")

    elif choice == 4:
        score = int(input("Enter scores to remove: "))
        if score in scores:
            scores.remove(score)
            print(f"Updated Scores {scores}")
        else:
            print("Score is not found.")

    elif choice == 5:
        if len(scores) > 0:
            removed = scores.pop()
            print(f"Last Score Removed {removed}")
            print(f"Updated Scores {scores}")
        else:
            print("No scores to remove.")

    elif choice == 6:
        search = int(input("Enter score to search: "))
        if search in scores:
            print(f"Number of Occurrences {scores.count(search)}")
            print(f"First Index {scores.index(search)}")
        else:
            print("Score not found.")

    elif choice == 7:
        if len(scores) > 0:
            total = sum(scores)
            average = total / len(scores)
            highest = max(scores)
            lowest = min(scores)

            print("===== SCORE STATISTICS =====")
            print("Scores:", scores)
            print("Number of Scores:", len(scores))
            print("Total Score:", total)
            print("Average Score:", average)
            print("Highest Score:", highest)
            print("Lowest Score:", lowest)
        else:
            print("No scores available.")

    elif choice == 8:
        print("[A] Ascending")
        print("[D] Descending")
        order = input("Enter sorting order: ").upper()

        if order == "A":
            scores.sort()
            print(f"Sorted Scores {scores}")
        elif order == "D":
            scores.sort(reverse = True)
            print(f"Sorted Scores {scores}")
        else:
            print("Invalid sorting order.")

    elif choice == 9:
        scores.reverse()
        print(f"Reversed Scores {scores}")

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print(f"Current Scores{scores}")

    elif choice == 11:
        scores = original.copy()
        print("Original scores successfully restored.")
        print(f"Current Scores {scores}")

    elif choice == 12:
        print("Thank you for using the system!")

    else:
        print("Invalid choice. Please select 1-12.")