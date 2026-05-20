def enroll_student(name, age, program):
    program = program.strip().lower()

    if program == 'playgroup':
        if age in (2, 3):
            return f"Accepted: {name} → Playgroup (₹4500)"
    elif program == 'nursery':
        if age in (4, 5):
            return f"Accepted: {name} → Nursery (₹7000)"

    return 'Rejected: Wrong age'


if __name__ == '__main__':
    student_name = input('Enter the student name: ')
    student_age_input = input('Enter the student age: ')
    student_program = input('Enter the student program: ')

    try:
        student_age = int(student_age_input)
    except ValueError:
        print('Rejected: Wrong age')
    else:
        print(enroll_student(student_name, student_age, student_program))