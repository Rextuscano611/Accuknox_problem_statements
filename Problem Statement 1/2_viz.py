import requests
import matplotlib.pyplot as plt

# getting studnt data from api
url = "https://raw.githubusercontent.com/stivenson/students-api/master/students.json"
response = requests.get(url)
data = response.json()

students = data['students']


names = []
scores = []

for student in students:
    name = student['name']
    grades = student['grades']
    avg = sum(grades) / len(grades)
    
    names.append(name)
    scores.append(avg)

# Calculate class average
class_avg = sum(scores) / len(scores)

print(f"Class Average: {class_avg:.5f}")

# Create bar chart
plt.bar(names, scores, color='skyblue')
plt.axhline(y=class_avg, color='red', linestyle='--', label=f'Class Avg: {class_avg:.2f}')
plt.title('Student Test Scores')
plt.xlabel('Student Name')
plt.ylabel('Average Score')
plt.legend()
plt.show()