class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age


class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("Employee:", self.getName(), self.getAge(),
              self.employee_id, self.department)


class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("Patient:", self.getName(), self.getAge(),
              self.patient_id, self.disease)


employee = Employee(input("Employee name: "), int(input("Employee age: ")),
                    input("Employee ID: "), input("Department: "))
patient = Patient(input("Patient name: "), int(input("Patient age: ")),
                  input("Patient ID: "), input("Disease: "))

employee.getEmployeeDetails()
patient.getPatientDetails()