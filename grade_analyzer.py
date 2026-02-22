mini student grade analyzer
# process_scores(students)
def process_scores(students):
    averages = {}
    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg
    return averages
  # Classify the Grades
def classify_grades(averages):
    grade_A = 90
    grade_B = 75
    grade_C = 60

    classified = {}

    for name, avg in averages.items():
        if avg >= grade_A:
            grade = "A"
        elif avg >= grade_B:
            grade = "B"
        elif avg >= grade_C:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


# Generate the Report
def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")

    passed = 0
    failed = 0

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"

        if status == "PASS":
            passed += 1
        else:
            failed += 1

        print(f"{name:<10} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")

    total = len(classified)

    print("================================")
    print(f"Total Students : {total}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


students = {
    "Alice": [85, 88, 86, 86],
    "Bob": [80, 65, 83, 62],
    "Clara": [95, 97, 96, 97]
}

averages = process_scores(students)
classified = classify_grades(averages)
generate_report(classified)
