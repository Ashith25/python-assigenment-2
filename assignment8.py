age_list = [24,25,26,27,28]
print(age_list)
name_list = ["Ashith","Hari","Rahul","Vyshak","arjun"]
print(name_list)
name_list.append("Yazhini")
print(name_list)
age_list.insert(2, 30)
print(age_list)
name_list.remove("Yazhini")
print(name_list)
age_list.pop()
print(age_list)
age_list.extend([29,30,26])
print(age_list)
age_list.sort(reverse=True)
print(age_list)
print("maximum age:",max(age_list))
print("minimum age:",min(age_list))
print("sum of ages:",sum(age_list))
print(name_list[0])
print(name_list[4])
print(name_list[2:4])
print(name_list[::-1])
student_mark = {
    "Ashith": 85,
    "Hari": 78,
    "Rahul": 75,
    "Vyshak":90,
    "Arjun":88,
}
print(student_mark)
print("Ashith's mark:",student_mark["Ashith"])
student_mark["Janani"] = 80
print(student_mark)
student_mark["Hari"] = 82
print(student_mark)
print("students_name:", student_mark.keys())
print("student marks:", student_mark.values())
print("student detials:", student_mark.items())
my_set = {'a','e','i','o','u','a','a','i'}
print(my_set)
set1 = {1,3,5,7,9}
set2 = {2,3,5,8,10}
print(set1)
print(set2)
print("union:", set1.union(set2))
print("intersection:",set1.intersection(set2))
score = int(input("enter your score (0-10):"))
if score < 0 or score > 10:
    print("Invalid score! Please enter a score between 0 and 10.")

elif score > 7:
    print("Above Average: Excellent performance! Keep it up.")

elif score >= 4:
    print("Average: Good effort! Keep practicing, there's room for improvement.")

else:
    print("Below Average: Need to improve your performance. Consistent practice will lead to better results.")