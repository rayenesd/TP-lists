# list exercise: 
# 1- create math and pyhsics students list
math_students = ["charlie", "kevin", "alise", "bob", "leo"]
physics_students = ["jack", "paolo", "alex", "bob", "charlie"]
print("math students: ", math_students)
print("physics students: ", physics_students)
# 2-add a new math student
new_math_st = [input("Add a new student in math group: ")]
math_students.extend(new_math_st)
print(math_students)
# 3-add a new physics student at index 2
new_physics_st = input("Add a new student in physics group: ")
physics_students.insert(1, (new_physics_st))
print(physics_students)
# 4- display lists alphabetically
print("math students: ")
math_students.sort()
for mt_st in math_students :
    print(mt_st)
print("physics students: ")
physics_students.sort()
for phys_st in physics_students :
    print(phys_st)
# 5- check and remove student from math list 
st_check = (input("enter student name: ")) 
if st_check in physics_students:
    physics_students.remove(st_check)
    print(st_check, "has been removed.")
else:
    print("This student wasn’t found.")
# 6-display lists of math & physics students 
print("Final math students list: ")
for st_math in math_students :
    print(st_math)
print("Final physics students list: ")
for st_phys in physics_students :
    print(st_phys)
# --------------done--------------