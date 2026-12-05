import csv


with open("grades.csv", "a", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Alan", 49])


f = open("grades.csv", "a", encoding="utf-8", newline="")
writer = csv.writer(f)
writer.writerow(["Tim", 45])

f.close()


f = open("grades_2.csv", "a", encoding="utf-8", newline="")
name = "Anna"
grade = 89
f.write(f"{name},{grade}")


f.close()
