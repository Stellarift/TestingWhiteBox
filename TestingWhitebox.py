import math

def triangle_info(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return "Ошибка: все стороны должны быть положительными числами"
    
    if a + b <= c or a + c <= b or b + c <= a:
        return "Ошибка: сумма двух сторон должна быть больше третьей"
    
    if a == b == c:
        triangle_type = "Равносторонний треугольник"
    elif a == b or a == c or b == c:
        triangle_type = "Равнобедренный треугольник"
    else:
        triangle_type = "Разносторонний треугольник"
    
    p = (a + b + c) / 2
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))
    
    return f"{triangle_type}, Площадь: {area:.2f}"

def triangle_by_angles(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return "Ошибка: все стороны должны быть положительными числами"
    
    if a + b <= c or a + c <= b or b + c <= a:
        return "Ошибка: сумма двух сторон должна быть больше третьей"
    
    angle_A = math.degrees(math.acos((b**2 + c**2 - a**2) / (2 * b * c)))
    angle_B = math.degrees(math.acos((a**2 + c**2 - b**2) / (2 * a * c)))
    angle_C = 180 - angle_A - angle_B
    
    if abs(angle_A - 90) < 0.001 or abs(angle_B - 90) < 0.001 or abs(angle_C - 90) < 0.001:
        triangle_type = "Прямоугольный треугольник"
    elif angle_A > 90 or angle_B > 90 or angle_C > 90:
        triangle_type = "Тупоугольный треугольник"
    else:
        triangle_type = "Остроугольный треугольник"
    
    p = (a + b + c) / 2
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))
    
    return f"{triangle_type}, Площадь: {area:.2f}"

def run_tests():
    test_cases = [
        (3, 4, 5, "Прямоугольный треугольник"),
        (5, 5, 5, "Равносторонний треугольник"),
        (5, 5, 8, "Равнобедренный треугольник"),
        (2, 3, 6, "Некорректный треугольник"),
        (-1, 2, 3, "Отрицательная сторона"),
        (0, 2, 3, "Нулевая сторона"),
        (7, 8, 9, "Остроугольный треугольник"),
        (6, 8, 11, "Тупоугольный треугольник"),
    ]
    
    print("ТЕСТИРОВАНИЕ:")
    for a, b, c, description in test_cases:
        result1 = triangle_info(a, b, c)
        result2 = triangle_by_angles(a, b, c)
        print(f"Стороны: {a},{b},{c} | {description}")
        print(f"По сторонам: {result1}")
        print(f"По углам: {result2}")
        print("-" * 40)

def main():
    while True:
        print("\nВЫБЕРИТЕ ДЕЙСТВИЕ:")
        print("1. Определить тип треугольника по сторонам")
        print("2. Определить тип треугольника по углам") 
        print("3. Запустить тестирование")
        print("4. Выйти")
        
        choice = input("Ваш выбор (1-4): ")
        
        if choice == '1':
            try:
                a = float(input("Сторона A: "))
                b = float(input("Сторона B: "))
                c = float(input("Сторона C: "))
                result = triangle_info(a, b, c)
                print(f"Результат: {result}")
            except ValueError:
                print("Ошибка: введите числа!")
                
        elif choice == '2':
            try:
                a = float(input("Сторона A: "))
                b = float(input("Сторона B: "))
                c = float(input("Сторона C: "))
                result = triangle_by_angles(a, b, c)
                print(f"Результат: {result}")
            except ValueError:
                print("Ошибка: введите числа!")
                
        elif choice == '3':
            run_tests()
            
        elif choice == '4':
            break
            
        else:
            print("Неверный выбор!")

if __name__ == "__main__":
    main()