'''Разработайте класс с полной инкапсуляцией, доступ к атрибутам которого и 
изменение данных реализуются через вызовы методов. В объектно
ориентированном программировании принято имена методов для извлечения 
данных начинать со слова get (взять), а имена методов, в которых свойствам 
присваиваются значения, – со слова set (установить). Например, get_field, 
set_field.'''

class Product:
    def __init__(self, name, price):
        self.__name = name
        self.__price = price

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_price(self):
        return self.__price
    
    def set_price(self, price):
        if isinstance(price, int) and price >= 0:
            self.__price = price
        else:
            print("Некорректное значение цены")

product = Product("Сметана", 75)
print(product.get_name())
print(product.get_price())

product.set_name("Молоко")
product.set_price(90)

print(product.get_name())
print(product.get_price())