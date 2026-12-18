# python-assigenment-2
## List (Creation, Modification and Access)
# 1. List Creation:
   
a. Created a list named age_list with five integer elements.

   **age_list = [24,25,26,27,28]**
   
b. Created a list named name_list with five string elements.

**name_list = ["Ashith", "Anandhu", "Hari", "Arjun", "Rahul"]**

# 2. List Operations / Modifications:
   
   a. Append the string "Yazhini" to name_list.
   
  **name_list.append("Yazhini")**
   
   b. Insert the element 30 at index 2 in age_list.
   
  **age_list.insert(2, 30)**

   c. Remove the string "Yazhini" from name_list.

  **name_list.remove("Yazhini")**
   
   d. Pop the last element from age_list.

  **age_list.pop()**
   
   e. Extend the age_list with additional ages [29, 30, 26].

   **age_list.extend([29, 30, 26])**
   
   f. Sort age_list in descending order.

 **age_list.sort(reverse=True)**
   
   g. Find Max age, Min age and sum of all ages from age_list.

  **print("Maximum age:", max(age_list))**
   
   **print("Minimum age:", min(age_list))**
   
  **print("Sum of ages:", sum(age_list))**

  # 3. Accessing List Elements:
a. print the first element of name_list

   **print(name_list[0])**
   
b. print the last element of name_list

  **print(name_list[4])**
     
c. print the element from index 2 to index 4 in name_list

**print(name_list[2:4])**

d. Print the elements of name_list in reverse order.

**print(name_list[::-1])**

# Dictionary (Creation, Modification and Access):

a. Create a dictionary named student_marks that maps the names of five
students to their marks (use scale of from 0 to 100).

**student_mark = {
    "Ashith": 85,
    "Hari": 78,
    "Rahul": 75,
    "Vyshak":90,
    "Arjun":88,
}**

 b. Access and print the mark of a specific student, of your choice.

 **print("Ashith's mark:",student_mark["Ashith"])**

 c. Add a new student "Janani" with a mark of 80 to the student_marks dictionary.

 **student_mark["Janani"] = 80**

 d. Update the mark of any one older student to 82.

 **student_mark["Hari"] = 82**

 e. Use the keys(), values(), and items() methods to print all keys, values, and
key-value pairs in the student_marks dictionary.

**print("students_name:", student_mark.keys())**

**print("student marks:", student_mark.values())**

**print("student detials:", student_mark.items())**

# Sets (Operations)

a. Create a set called my_set with following values:
['a','e','i','o','u','a','a','i']
Analyse the output and provide explanation for the same.

**my_set = {'a','e','i','o','u','a','a','i'}**

**Explanation:**

**- A set does not allow duplicate values.**

**- Duplicate values such as 'a' and 'i' are automatically removed.**

**- A set does not maintain a guaranteed order.**

b. Attempt to change the value of my_set[4] = 's'. If code throws an error, provide
an explanation.

**my_set[4] = 's'**

**Reason:**

**This code produces a TypeError.**

**Sets are unordered collections.**

**therefor we cannot access or modify using an index** 

c. Create two sets:

set1 with values: {1, 3, 5, 7, 9}
set2 with values: {2, 3, 5, 8, 10}

**set1 = {1, 3, 5, 7, 9}**

**set2 = {2, 3, 5, 8, 10}**

d. Compute and print the union and intersection of set1 and set2.

**print("Union:", set1.union(set2))**

**print("intersection:" , set1.intersection(set2))**

# Operators & Conditional Statements : (IF, ELIF, ELSE)

# Performance Category Program:

1. Prompt user for Input. Score range should be from 0 to 10 (both inclusive).

   **score = int(input("Enter your score (0 to 10): "))**
   

**if score < 0 or score > 10:
    print("Invalid score! Please enter a score between 0 and 10.")**
    

**elif score > 7:
    print("Above Average: Excellent performance! Keep it up.")**
    

**elif score >= 4:
    print("Average: Good effort! Keep practicing, there's room for improvement.")**
    

**else:
    print("Below Average: Need to improve your performance. Consistent practice will lead to better results.")**
