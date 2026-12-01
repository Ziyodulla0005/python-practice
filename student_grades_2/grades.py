def average(scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)


def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def best_student(records):
    return max(records, key=lambda name: average(records[name]))


def best_student(records):
    return max(records, key=lambda name: average(records[name]))


def class_average(records):
    all_scores = [score for scores in records.values() for score in scores]
    return average(all_scores)


def build_report(records):
    lines = []
    for name, scores in records.items():
        mean = average(scores)
        lines.append(f"{name}: {mean:.1f} ({letter_grade(mean)})")
    return lines


def class_average(records):
    all_scores = [score for scores in records.values() for score in scores]
    return average(all_scores)


if __name__ == "__main__":
    records = {
        "Ali": [90, 85, 100],
        "Dilnoza": [72, 65, 80],
        "Jasur": [55, 62, 48],
    }
    for line in build_report(records):
        print(line)
    print("Best student:", best_student(records))
    print("Class average:", round(class_average(records), 1))
