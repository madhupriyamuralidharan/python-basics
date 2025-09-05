course_name = "Python Programming"
print(len(course_name))
print(course_name[0])
print(course_name[-1])
print(course_name[0:6])
print(course_name[7:])
print(course_name[:10])
course = "Python\"Programming"  # escape sequences /, //, /n
print(course)
course = "Java\nprogramming"
print(course)
first = "Madhu"
last = "Murali   "
full = f"{first} {last}"
# full = f"{len(first)} {2 + 2}"
print(full)
print(course_name.upper())
print(course.lower())
print(course.title())
print(last.strip())
print(course.find("pro"))
print(course.replace("p", "j"))
print("pro" in course)
print("pro" in first)
print("Mur" not in course_name)

print("bag" > "apple")
print("bag" > "BAG")
print(ord("b"))
print(ord("B"))
print(ord("a"))
