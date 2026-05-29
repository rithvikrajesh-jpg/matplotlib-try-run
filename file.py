import matplotlib.pyplot as plt

student_name = "John Doe"
print(f"Student Name: {student_name}")
subjects = ['natural science',  'social science', "intro to sociology",]
scores = [ 20, 50, 60,]

plt.bar(subjects, scores ,color="brown")
plt.xlabel("subjects")
plt.ylabel('scores')
plt.title("exam mark area")
plt.show()