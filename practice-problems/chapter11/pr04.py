class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def __add__(self, other):
        new_real = self.real + other.real
        new_img = self.img + other.img

        return Complex(new_real, new_img)
    
    def __mul__(self, other):
        # Applying the algebraic FOIL method formula
        new_real = (self.real * other.real) - (self.img * other.img)
        new_img = (self.real * other.img) + (self.img * other.real)

        return Complex(new_real, new_img)
    
    def __str__(self):
        return f"{self.real} + {self.img}i"
    
c1 = Complex(2, 4)

print(c1)

c2 = Complex(4, 2)

print("Adding:", c1 + c2)
print("Multiplying:", c1 * c2)