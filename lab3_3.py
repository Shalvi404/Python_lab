import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate, optimize, interpolate

hours = np.arange(0, 24)
temps = np.array([
    20.0, 19.5, 19.0, np.nan, 18.0, np.nan, 17.5, np.nan,
    20.0, 22.0, 24.0, 25.0, np.nan, 26.0, 27.0, 26.5,
    25.0, 24.0, np.nan, 23.0, 22.0, np.nan, 21.0, 20.5
])

known_hours = []
known_temps = []
for i in range(len(temps)):
    if not np.isnan(temps[i]):
        known_hours.append(int(hours[i]))
        known_temps.append(float(temps[i]))

f = interpolate.interp1d(known_hours, known_temps, kind='linear')

hourly_temps = f(hours)

res_min = optimize.minimize_scalar(lambda h: f(h), bounds=(0, 23), method='bounded')
res_max = optimize.minimize_scalar(lambda h: -f(h), bounds=(0, 23), method='bounded')

min_hour=res_min.x
min_temp=f(res_min.x)
max_hour=res_max.x
max_temp=f(res_max.x)

mean_temp = integrate.trapezoid(hourly_temps, hours) / (hours[-1] - hours[0])

crossings = []
for i in range(len(hours) - 1):
    a, b = hours[i], hours[i + 1]
    fa = f(a) - 22
    fb = f(b) - 22

    if fa == 0:
        crossings.append(float(a))
    elif fa * fb < 0:
        r = optimize.root_scalar(lambda x: f(x) - 22, bracket=(a, b))
        crossings.append(r.root)

print(f"Известные часы: {known_hours}")

print("\nТемпература на каждый час:")
i = 0
while i < len(hours):
    print(f"  {hours[i]}:00 — {hourly_temps[i]:.2f}")
    i += 1

print(f"\nМинимум: {min_temp:.2f} в {min_hour:.2f} ч")
print(f"Максимум: {max_temp:.2f} в {max_hour:.2f} ч")
print(f"Средняя температура за день: {mean_temp:.2f}")

print("\nПересечения отметки 22:")
for c in crossings:
    print(f"в {c:.2f} ч")

plt.figure(figsize=(10, 6))

plt.scatter(known_hours, known_temps, color='black', label='Исходные данные', zorder=3)

plt.plot(hours, f(hours), color='blue', label='Кривая температуры')

plt.plot(min_hour, min_temp, 'go', markersize=8, label=f'Минимум ({min_temp:.1f})')
plt.plot(max_hour, max_temp, 'ro', markersize=8, label=f'Максимум ({max_temp:.1f})')

plt.axhline(22, color='red', linestyle='--', label='Норма')

plt.title('Температура воздуха за сутки')
plt.xlabel('Час')
plt.ylabel('Температура')
plt.xticks(range(0, 24))
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()