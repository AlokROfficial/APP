partners = [
    ["D101", "Rahul", (12, 11), "Available", 8, 5],
    ["D102", "Anu", (9, 8), "Available", 4, 4],
    ["D103", "Kiran", (9, 8), "Busy", 4, 3],
    ["D104", "John", (11, 9), "Available", 2, 5]
]

restaurant = (6, 7)

available = []

for p in partners:
    if p[3] == "Available":
        x = p[2][0]
        y = p[2][1]

        distance = ((x - restaurant[0]) ** 2 + 
                    (y - restaurant[1]) ** 2) ** 0.5

        available.append((distance, p))

if available:
    available.sort()
    selected = available[0][1]

    selected[3] = "Busy"
    selected[4] += 1

    print("Delivery Assigned to", selected[0])
else:
    print("All delivery partners are busy. Order added to waiting queue.")