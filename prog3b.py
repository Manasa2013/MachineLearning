
#Q)we have given a data of employess with id e1,e2,e3,e4,e5 and 
# their salary is 25k,30k,35,40k,50k respectively. 
#Write a python program to calculate new salary of employees where new_sal=sal*1.15K
salaries = {'e1': 25000, 'e2': 30000, 'e3': 35000, 'e4': 40000, 'e5': 50000}
new_salaries = {emp_id: salary * 1.15 for emp_id, salary in salaries.items()}
print("New Salaries of Employees:")
for emp_id, new_salary in new_salaries.items():
    print(f"{emp_id}: {new_salary:.2f}")