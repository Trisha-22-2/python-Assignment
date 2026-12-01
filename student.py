import matplotlib.pyplot as plt

branches = ['CSE', 'ECE', 'ME', 'CE', 'EE']
students = [120, 90, 65, 75, 80]

plt.bar(branches, students, color='skyblue', edgecolor='black')
plt.title('Number of Students Enrolled in Different Engineering Branches')
plt.xlabel('Engineering Branch')
plt.ylabel('Number of Students')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
