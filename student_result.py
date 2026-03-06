def get_mark(subject_num):
    while True:
        try:
            mark = float(input(f"Enter mark for subject {subject_num} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Error: Mark must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a valid number.")

def main():
    while True:
        print("\n" + "="*30)
        name = input("Enter student name (or type 'Exit' to quit): ")
        
        if name.lower() == 'exit':
            print("Exiting program. Goodbye!")
            break
        
        marks = []
        for i in range(1, 4):
            marks.append(get_mark(i))
        
        average = sum(marks) / len(marks)
        
        print(f"\nStudent Name: {name}")
        print(f"Average Mark: {average:.2f}")
        
        if average >= 75:
            print("Result: Pass (Grade A)")
        elif average >= 60:
            print("Result: Pass (Grade B)")
        elif average >= 40:
            print("Result: Pass (Grade C)")
        else:
            print("Result: Fail")

if __name__ == "__main__":
    main()
