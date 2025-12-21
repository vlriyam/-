''' В уроке пример с классом Natural имеет недостаток. Так при инициации 
объекта значение поле number корректируется, однако ничего не мешает 
позже за пределами класса присвоить этому полю некорректное значение, 
минуя проверку методом __test. Исправьте этот недочет, оставив 
возможность присвоения полю number за пределами класса, а также не 
запрещая объектам заводит другие поля'''

class Natural:
    def __init__(self, n):
        self.__origin = n
        self.number = self.__test()
    
    def __test(self):
        if type(self.__origin) is int and self.__origin > 0:
            return self.__origin
        else:
            print(f"Значение {self.__origin} было преобразовано к 1")
            return 1
        
    @property
    def number(self):
        return self._number
    
    @number.setter
    def number(self, value):
        if isinstance(value, int) and value > 0:
            self._number = value
        else:
            print(f"Некорректное значение {value}. Остается старое: {self._number}")


a = Natural(34)
b = Natural(-134)
c = Natural("Hi")

print(a.number, b.number, c.number)

a.number = -3
print(a.number, b.number, c.number)

a.number = 200
print(a.number, b.number, c.number)