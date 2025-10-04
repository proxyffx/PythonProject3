try:
 x = 2

 sin_x_approx = x - (x**3)/6 + (x**5)/120

 x_power_sin = 1
 temp = sin_x_approx
 base = x
 while temp > 0:
    x_power_sin *= base
    temp -= 1

 cos_part_approx = 1 - (x_power_sin**2)/2

 exp_2x_approx = 1 + 2*x + (2*x)**2/2 + (2*x)**3/6

 sqrt_approx = x / 2
 for _ in range(5):
    sqrt_approx = (sqrt_approx + x/sqrt_approx) / 2

 second_part_approx = exp_2x_approx / sqrt_approx

 y_approx = cos_part_approx + second_part_approx

 x = float(input("Введит езначение х:"))
 print(f"Упрощенный расчет при x = {x}:")
 print(f"y ≈ {y_approx}")
except ValueError:
    print("Введите коректное значение")