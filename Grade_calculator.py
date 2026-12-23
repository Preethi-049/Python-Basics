mark = int(input("Enter your mark: "))

if mark >= 90 and mark <= 100:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >= 70:
    print("Grade C")
elif mark >= 50:
    print("Grade D")
elif mark >= 0:
    print("Fail")
else:
    print("Invalid mark")