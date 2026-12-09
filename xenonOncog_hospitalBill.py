class Patient():

    def __init__(self, name, bill_amount):
        self._name = name
        self._bill_amount = bill_amount

    @property
    def name(self):
        return self._name

    @property
    def bill_amount(self):
        return self._bill_amount

    @name.setter
    def name(self, name):
        self._name = name

    @bill_amount.setter
    def bill_amount(self, bill_amount):
        if bill_amount < 0:
            raise ValueError("Bill amount cannot be negative.")
        self._bill_amount = bill_amount 

    def calculate_bill(self):
        return self._bill_amount

class SeniorParent(Patient):

    def __init__(self, name, bill_amount):
        super().__init__(name, bill_amount)
        self._discount = 0.2

    def calculate_bill(self):
        return self._bill_amount * (1 - self._discount)

    @property
    def bill_amount(self):
        return self._bill_amount

class PhilHealth(Patient):

    def __init__(self, name, bill_amount):
        super().__init__(name, bill_amount)
        self._discount = 0.15

    def calculate_bill(self):
        return self._bill_amount * (1 - self._discount)

    @property
    def bill_amount(self):
        return self._bill_amount

regular_patient = Patient("Juan Dela Cruz", 15000)
senior_patient = SeniorParent("Maria Santos", 15000)
philhealth_patient = PhilHealth("Pedro Reyes", 15000)

regular_bill = regular_patient.calculate_bill()
senior_bill = senior_patient.calculate_bill()
philhealth_bill = philhealth_patient.calculate_bill()

print(f"\nRegular Patient: {regular_patient.name}, \nOriginal Bill: P{regular_patient.bill_amount}, \nBill Amount: P{regular_bill}")
print(f"\nSenior Patient: {senior_patient.name}, \nOriginal Bill: P{senior_patient.bill_amount}, \nBill Amount: P{senior_bill}")
print(f"\nPhilHealth Patient: {philhealth_patient.name}, \nOriginal Bill: P{philhealth_patient.bill_amount}, \nBill Amount: P{philhealth_bill}")   