def activity_selection(activities):

    # Sort activities by finishing time
    activities = sorted(activities, key=lambda x: x[1])
    # Sort activities according to finishing time in ascending order
    # for i in range(len(activities)):
    #    for j in range(i + 1, len(activities)):
    #    if activities[i][1] > activities[j][1]:
    #        activities[i], activities[j] = activities[j], activities[i]

    selected = []
    last_finish = float("-inf") # negative infinity

    for start, finish in activities:

        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish

    return selected


activities = [
    (1, 4),
    (3, 5),
    (0, 6),
    (5, 7),
    (8, 9),
    (5, 9)
]

result = activity_selection(activities)

print("Selected Activities:", result)
print("Maximum Activities:", len(result))
