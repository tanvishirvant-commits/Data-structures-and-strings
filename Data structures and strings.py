#Task 1

students={"Alice":85,"Bob":92,"Charlie":78,"Diana":95,"Mark":80}
name=input("Enter the student's name:")
marks=students.get(name)
if marks is not None:
    print(f"{name}'s marks:{marks}")
else:
    print("student not found.")

#Task 2

numbers=list(range(1,11))
first_five=numbers[:5]
reversed_five=first_five[::-1]
print("original list:",numbers)
print("Extracted first five elements:",first_five)
print("Reversed extracted elements:",reversed_five)
