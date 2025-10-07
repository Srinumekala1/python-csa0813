def find_averages():
    positives = []
    negatives = []
    print("Enter numbers (-1 to stop):")
    while True:
        num = int(input())
        if num == -1:
            break
        elif num > 0:
            positives.append(num)
        elif num < 0:
            negatives.append(num)
    avg_pos = sum(positives) / len(positives) if positives else 0
    avg_neg = sum(negatives) / len(negatives) if negatives else 0
    print(f"avg negative number is {int(avg_neg)}, avg positive number is {int(avg_pos)}")
