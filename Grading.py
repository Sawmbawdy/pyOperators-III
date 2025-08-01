a = input("Enter you test score for Math: ")
b = input("Enter you test score for Science: ")
c = input("Enter you test score for English: ")
d = input("Enter you test score for History: ")
e = input("Enter you test score for Geography: ")

tot = int(a) + int(b) + int(c) + int(d) + int(e)
avg = tot / 5

if avg >= 90:
    print("Your grade is A.")
elif avg >= 80:
    print("Your grade is B.")
elif avg >= 70:
    print("Your grade is C.")
elif avg >= 60:
    print("Your grade is D.")
elif avg >= 50:
    print("Your grade is F.")