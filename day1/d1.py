with open("input.txt") as f:
    three_most_appeared = []

    while True:
        line = f.readline()
        if not line:
            break

        line_int = int(line.strip())

        if line_int in three_most_appeared:
        # three_most_appeared.append(line_int)
        # print(line_int)

