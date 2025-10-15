import os
import time

# Цвета
BLUE = '\u001b[44m'
WHITE = '\u001b[47m'
RED = '\u001b[41m'
END = '\u001b[0m'


def draw_flag(height):
    """Рисует флаг Франции."""
    for _ in range(height):
        print(f"{BLUE}{'  ' * 4}{WHITE}{'  ' * 4}{RED}{'  ' * 4}{END}")


def draw_pattern(size):
    """Рисует шахматный узор."""
    for i in range(size):
        row = ""
        for j in range(size):
            row += (WHITE + "  " + END) if (i + j) % 2 == 0 else "  "
        print(row)


def draw_graph(x_scale=3, y_range=9):
    """Рисует график y = x^2."""
    print("\nГрафик y = x^2:")
    for y in range(y_range, -1, -1):
        row = ""
        for x in range(2 * y_range + 3):  # Адаптируем ширину под y_range
            if round((x / x_scale) ** 2) == y:
                row += (WHITE + " " + END)
            elif x == 0:
                row += "|"
            elif y == 0 and x % 2 == 0:
                row += "-"
            else:
                row += " "
        print(row)


def draw_diagram(file_path="sequence.txt", bar_length=20):
    """Рисует диаграмму на основе данных из файла."""
    print("\nДиаграмма:")
    try:
        with open(file_path, "r") as f:
            nums = [float(x) for x in f.read().split()]
    except FileNotFoundError:
        print(f"Файл {file_path} не найден.")
        return

    less = sum(1 for n in nums if n < 0)
    more = sum(1 for n in nums if n > 0)
    total = less + more

    if total == 0:
        print("В файле нет чисел больше или меньше нуля.")
        return

    less_bars = "#" * (less * bar_length // total)
    more_bars = "#" * (more * bar_length // total)

    print("Меньше 0:", less_bars, f"{less}/{total}")
    print("Больше 0:", more_bars, f"{more}/{total}")


def animate(num_frames=3, num_lines=5):
    """Создает простую анимацию с флагом."""
    print("\nАнимация:")
    for f in range(num_frames):
        os.system("cls" if os.name == "nt" else "clear")
        for _ in range(num_lines):
            if f % 2 == 0:
                print(f"{BLUE}{'  ' * 4}{WHITE}{'  ' * 4}{RED}{'  ' * 4}{END}")
            else:
                print(f"{RED}{'  ' * 4}{WHITE}{'  ' * 4}{BLUE}{'  ' * 4}{END}")
        time.sleep(0.7)
    os.system("cls" if os.name == "nt" else "clear")
    print("Анимация завершена")


# Основная часть программы
if __name__ == "__main__":
    print("1. Флаг Франции:")
    draw_flag(height=8)
    time.sleep(2)

    print("\n2. Узор:")
    draw_pattern(size=4)
    time.sleep(2)

    draw_graph()
    time.sleep(3)

    draw_diagram()
    time.sleep(3)

    animate()
