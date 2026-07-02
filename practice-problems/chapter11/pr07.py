class Vector:
    def __init__(self, list):
        self.i, self.j, self.k = list
        self.list = list

    def __add__(self, other):
        new_i = self.i + other.i
        new_j = self.j + other.j
        new_k = self.k + other.k

        return Vector([new_i, new_j, new_k])
    
    def __mul__(self, other):
        dot_product = (self.i * other.i) + (self.j * other.j) + (self.k * other.k)
        return dot_product
    
    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"
    
    def __len__(self):
        return len(self.list)

v1 = Vector([2, 4, 1])
v2 = Vector([3, 4, 3])

print(len(v1))

# print(v1 + v2)
# print(v1 * v2)