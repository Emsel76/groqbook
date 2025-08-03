from timetable import Timetable

def print_menu():
    """Prints the main menu."""
    print("\n--- Timetable Menu ---")
    print("1. Add Course")
    print("2. View Timetable")
    print("3. Delete Course")
    print("4. Exit")
    print("--------------------")

def add_course(timetable):
    """Prompts user for course details and adds it to the timetable."""
    print("\n--- Add a New Course ---")
    name = input("Enter course name: ")
    day = input("Enter day of the week (e.g., Monday): ")
    start_time = input("Enter start time (e.g., 09:00): ")
    end_time = input("Enter end time (e.g., 11:00): ")
    teacher = input("Enter teacher's name: ")
    room = input("Enter room number: ")

    # Basic validation to ensure required fields are not empty
    if not all([name, day, start_time, end_time]):
        print("\n[Error] Course name, day, start time, and end time are required.")
        return

    course = {
        "name": name,
        "day": day.capitalize(),
        "start_time": start_time,
        "end_time": end_time,
        "teacher": teacher,
        "room": room
    }
    timetable.add_course(course)
    print(f"\nCourse '{name}' added successfully.")

def print_courses(courses):
    """Prints a list of courses in a formatted table."""
    if not courses:
        print("\nNo courses to display for the selected period.")
        return
        
    headers = ["Name", "Day", "Time", "Teacher", "Room"]
    # Calculate column widths based on headers and data
    col_widths = {h: len(h) for h in headers}
    for course in courses:
        col_widths["Name"] = max(col_widths["Name"], len(course.get("name", "")))
        col_widths["Day"] = max(col_widths["Day"], len(course.get("day", "")))
        time_str = f"{course.get('start_time', '')}-{course.get('end_time', '')}"
        col_widths["Time"] = max(col_widths["Time"], len(time_str))
        col_widths["Teacher"] = max(col_widths["Teacher"], len(course.get("teacher", "")))
        col_widths["Room"] = max(col_widths["Room"], len(course.get("room", "")))

    # Print header
    header_line = " | ".join([h.ljust(col_widths[h]) for h in headers])
    print("\n" + header_line)
    print("-" * len(header_line))

    # Print rows
    for course in courses:
        time_slot = f"{course.get('start_time', '')}-{course.get('end_time', '')}"
        row = [
            course.get("name", "").ljust(col_widths["Name"]),
            course.get("day", "").ljust(col_widths["Day"]),
            time_slot.ljust(col_widths["Time"]),
            course.get("teacher", "").ljust(col_widths["Teacher"]),
            course.get("room", "").ljust(col_widths["Room"])
        ]
        print(" | ".join(row))

def view_timetable(timetable):
    """Displays the timetable for the week or a specific day."""
    print("\n--- View Timetable ---")
    print("1. View full week")
    print("2. View a specific day")
    choice = input("Enter your choice (1-2): ")

    if choice == '1':
        print("\n--- Full Weekly Timetable ---")
        courses = timetable.get_all_courses()
        print_courses(courses)
    elif choice == '2':
        day = input("Enter the day you want to view (e.g., Monday): ").strip()
        print(f"\n--- Timetable for {day.capitalize()} ---")
        courses = timetable.get_courses_for_day(day)
        print_courses(courses)
    else:
        print("\nInvalid choice. Please select 1 or 2.")

def delete_course(timetable):
    """Prompts user for a course name and deletes it."""
    print("\n--- Delete a Course ---")
    course_name = input("Enter the name of the course to delete: ").strip()
    if timetable.delete_course(course_name):
        print(f"\nCourse '{course_name}' deleted successfully.")
    else:
        print(f"\nCourse '{course_name}' not found.")

def main():
    """Main function to run the timetable application."""
    timetable = Timetable()
    
    while True:
        print_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            add_course(timetable)
        elif choice == '2':
            view_timetable(timetable)
        elif choice == '3':
            delete_course(timetable)
        elif choice == '4':
            print("\nExiting Timetable. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
