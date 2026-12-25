def grade(average):
    if average >= 17:
        return "A"
    elif average >= 14:
        return "B"
    elif average >= 10:
        return "C"
    else:
        return "F"


def is_valid_name(text):
    text = text.strip()
    if text == "":
        return False
    if text.replace(" ", "").isalpha():
        return True

    return False


def read_score(prompt):
    while True:
        text = input(prompt).strip()
        if text.isdecimal():
            score = int(text)
            if score >= 0 and score <= 20:
                return score
        print("Please enter a whole number between 0 and 20.")


def print_report(report):
    print("Name | Average | Grade")
    print(report)


def main():
    student_count = 0
    total_score = 0
    passed_count = 0
    a_count = 0
    b_count = 0
    c_count = 0
    f_count = 0
    best_avg = -1
    best_name = ""
    report = ""

    while True:
        name = input("Student name or End:").strip()
        if name.lower() == "end":
            break
        if not is_valid_name(name):
            print("Use letters and spaces only.")
            continue
        name = name.title()
        s1 = read_score("Score 1 (0-20):")
        s2 = read_score("Score 2 (0-20):")
        s3 = read_score("Score 3 (0-20):")
        average = round((s1 + s2 + s3) / 3, 2)

        if average > best_avg:
            best_avg = average
            best_name = name

        letter = grade(average)
        if letter == "A":
            a_count += 1
        elif letter == "B":
            b_count += 1
        elif letter == "C":
            c_count += 1
        elif letter == "F":
            f_count += 1

        student_count += 1
        total_score += s1 + s2 + s3

        if average >= 10:
            passed_count += 1

        report += f"{name[:16]:<16} | {average:>6.2f} | {letter}\n"

    if student_count == 0:
        print("No students were recorded.")
    else:
        class_average = round(total_score / (3 * student_count), 2)
        print_report(report)
        print(f"Class average: {class_average:.2f}")
        print(f"Best student: {best_name} ({best_avg:.2f})")
        print(f"Total students: {student_count}")
        print(f"Passed students: {passed_count}")
        print(f"A/B/C/F: {a_count} / {b_count} / {c_count} / {f_count}")
        


main()
