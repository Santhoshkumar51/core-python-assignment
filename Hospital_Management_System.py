number_of_patients = int(input("Enter the number of patients to admit:"))
patients=[]
for i in range(number_of_patients):
    name = input(f"Enter the name of patient {i+1}: ")
    age=int(input(f"Enter the age of {name}: "))
    disease=input(f"Enter the disease of {name}: ")
    patients.append({'name':name,'age':age,'disease':disease}) 
search_disease=input("enter disease to search patients")
founded_patients=[]
for patient in patients:
    if(patient['disease'].lower()==search_disease.lower()):
        founded_patients.append(patient['name'])
print(f'Patinets with {search_disease}: {founded_patients}')