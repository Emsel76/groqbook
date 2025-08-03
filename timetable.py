import json

class Timetable:
    def __init__(self, filename="timetable.json"):
        self.filename = filename
        self.courses = []
        self.load_courses()

    def add_course(self, course):
        """Adds a course to the timetable."""
        self.courses.append(course)
        self.save_courses()

    def delete_course(self, course_name):
        """Deletes a course from the timetable by name."""
        initial_len = len(self.courses)
        self.courses = [c for c in self.courses if c['name'].lower() != course_name.lower()]
        if len(self.courses) < initial_len:
            self.save_courses()
            return True
        return False

    def get_courses_for_day(self, day):
        """Returns a list of courses for a specific day."""
        return [c for c in self.courses if c['day'].lower() == day.lower()]

    def get_all_courses(self):
        """Returns all courses, sorted by day and start time."""
        days_of_week = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
        day_order = {day: i for i, day in enumerate(days_of_week)}

        sorted_courses = sorted(
            self.courses,
            key=lambda c: (day_order.get(c['day'].lower(), 7), c.get('start_time', ''))
        )
        return sorted_courses

    def save_courses(self):
        """Saves the timetable to a JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.courses, f, indent=4)

    def load_courses(self):
        """Loads the timetable from a JSON file."""
        try:
            with open(self.filename, 'r') as f:
                self.courses = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.courses = []
