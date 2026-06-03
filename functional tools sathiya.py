names = ["Arun", "Bala", "Charan", "Divya", "Esha"]
marks = [45, 82, 67, 30, 90]

# 1. zip
combined = list(zip(names, marks))
print("Combined:", combined)

# 2. filter (marks > 50)
filtered = list(filter(lambda x: x[1] > 50, combined))
print("Filtered:", filtered)

# 3. map (Name - Grade)
result = list(map(
    lambda s: f"{s[0]} - " + (
        "A" if s[1] >= 80 else
        "B" if s[1] >= 60 else
        "C"
    ),
    filtered
))
print("Grades:", result)

# 4. list comprehension (Grade A names)
top_students = [s[0] for s in filtered if s[1] >= 80]
print("Top Students:", top_students)
