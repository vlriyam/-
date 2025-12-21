"""ОБОИ. Композиция и агрегирование 18.12"""

class Win_Door:
    def __init__(self, x, y):
        self.__width = x
        self.__height = y
        self.square = x * y

class Room:
    def __init__(self, x, y, z, win_door_count):
        self.__width = x
        self.__height = y
        self.__length = z
        self.__win_door_list = []
        self.__square_calc()

    def __square_calc(self):
        self.__square = 2 * self.__height * self.__width + 2 * self.__height * self.__length

    def get_square(self):
        return self.__square

    def add_win_door(self, x, y):
        self.__win_door_list.append(Win_Door(x, y))

    def effective_square(self):
        work_square = self.__square
        for i in self.__win_door_list:
            work_square -= i.square
        return work_square

    def input_win_doors(self, win_door_count):
        print(f"Введите параметры {win_door_count} окон/дверей:")
        for i in range(win_door_count):
            print(f"Окно/дверь {i+1}:")
            w = float(input("Ширина: "))
            h = float(input("Высота: "))
            self.add_win_door(w, h)
        print("Ввод окон/дверей завершён.")

    def count_wallpapers_rolls(self, roll_width, roll_length):
        roll_area = roll_width * roll_length
        rolls_needed = self.__square / roll_area
        return int(rolls_needed) + (1 if rolls_needed % 1 > 0 else 0)

length = float(input("Введите длину комнаты: "))
width = float(input("Введите ширину комнаты: "))
height = float(input("Введите высоту комнаты: "))
num_windows_doors = int(input("Введите количество окон/дверей: "))
room = Room(width, height, length, num_windows_doors)
room.input_win_doors(num_windows_doors)

print(f"Общая площадь стен: {room.get_square():.2f} кв.м")
print(f"Площадь без окон/дверей: {room.effective_square():.2f} кв.м")

roll_width = float(input("Введите ширину рулона: "))
roll_length = float(input("Введите длину рулона: "))
rolls = room.count_wallpapers_rolls(roll_width, roll_length)
print(f"Необходимое количество целых рулонов обоев: {rolls}")
