# Task 1
list1 = list(input("Enter numbers for list1 :").split())
list2 = list(input("Enter numbers for list2 : ").split())

merged_list = list1 + list2
merged_list.sort()

print("Sorted merged list:", merged_list)


# Task 2
list1 = list(input("Enter numbers for list1: ").split())
list2 = list(input("Enter numbers for list2: ").split())

merged_list = list1 + list2
print("Smallest element:", min(merged_list))
print("Largest element:", max(merged_list))


# Task 3
birthdays = {
    "Albert Einstein": "03/14/1879",
    "Benjamin Franklin": "01/17/1706",
    "Ada Lovelace": "12/10/1815"
  }


person = input("Who's birthday do you want to look up? ")

if person in birthdays:
    print(f"{person}'s birthday is {birthdays[person]}")
else:
    print("Sorry, we don't have that birthday information.")


# Task 4
sample_dict = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New York"
}

keys = ["name", "salary"]
new_dict = {k: sample_dict[k] for k in keys}

print("New dictionary:", new_dict)
