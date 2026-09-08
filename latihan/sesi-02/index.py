foods = ["Nasi", "Sate", "Bakso"]

foods.append("Pizza")
foods.insert(3, "Spageti")
# foods.remove("Nasi")
foods.pop(0)

total_makanan = len(foods)
print('============= data makanan ==============')
print(foods, '| Total Makanan =',total_makanan)


student = {
    "name":"Budi",
    "age":21,
    "score":90
}

student["Address"] = "Bogor"
student["score"] = 65

print('============= data siswa ==============')
# print(student)
# print('                 ')
# print(student.items())
# print(student.keys())
# print(student.values())

for key, value in student.items():
    print(f"  {key}: {value}")