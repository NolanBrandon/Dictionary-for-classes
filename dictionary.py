course_rooms = {
    "CSC101": 3004,
    "CSC102": 4501,
    "CSC103": 6755,
    "NET110": 1244,
    "COM241": 1411
}

course_teachers = {
    "CSC101": "Haynes",
    "CSC102": "Alvarado",
    "CSC103": "Rich",
    "NET110": "Burke",
    "COM241": "Lee"
}

course_times = {
    "CSC101": "8:00 a.m.",
    "CSC102": "9:00 a.m.",
    "CSC103": "10:00 a.m.",
    "NET110": "11:00 a.m.",
    "COM241": "1:00 p.m."
}

user_course = input("Type a course number: ").strip().upper()

if user_course not in course_rooms:
    print("Sorry, that course does not exist.")
else:
    room = course_rooms[user_course]
    teacher = course_teachers[user_course]
    time = course_times[user_course]

    print("Course:", user_course)
    print("Room:", room)
    print("Instructor:", teacher)
    print("Time:", time)
