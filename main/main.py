# 2-misol
class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.__salary = salary

    def set_salary(self, hr_obj, new_salary):
        if isinstance(hr_obj, HR):
            self.__salary = new_salary
            print(f"{self.name} uchun ish haqi {new_salary} so‘m etib belgilandi.")
        else:
            print("Xatolik: faqat HR xodimi ish haqini o‘zgartira oladi!")

    def get_salary(self, requester):
        if isinstance(requester, Manager):
            return self.__salary
        else:
            return "Maxfiy"

    def info(self):
        print(f"Ism: {self.name}, Lavozim: {self.position}")


class HR(Employee):
    def __init__(self, name):
        super().__init__(name, "HR", 0)


class Manager(Employee):
    def __init__(self, name):
        super().__init__(name, "Manager", 0)
