import math

class basic_calc:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def addition(self):
        return self.a + self.b

    def subtraction(self):
        return self.a - self.b

    def multiplication(self):
        return self.a * self.b

    def division(self):
        if self.b == 0:
            return "Error: Division by zero"
        return self.a / self.b


class s_calc(basic_calc):  # Inherits from basic_calc
    def factorial(self):
        return math.factorial(self.a)

    def x_power_y(self):
        return self.a ** self.b

    def log(self):
        return math.log10(self.a)

    def ln(self):
        return math.log(self.a)


# Example usage
obj = s_calc(5, 3)
print("Addition:", obj.addition())
print("Subtraction:", obj.subtraction())
print("Multiplication:", obj.multiplication())
print("Division:", obj.division())
print("Factorial:", obj.factorial())
print("Power:", obj.x_power_y())
print("Log (base 10):", obj.log())
print("Natural Log:", obj.ln())
