def average(scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)


if __name__ == "__main__":
    print(average([90, 85, 100]))
