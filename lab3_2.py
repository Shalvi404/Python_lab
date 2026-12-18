import numpy as np

students= 22
subjects = 5
subjects_name = ["Матанал.", "Механика", "Python", "ОРЭ", "Английский"]

ratings = np.random.randint(2, 6, size=(students, subjects))

student_avg = ratings.mean(axis=1)

best_idx = student_avg.argmax()
worst_idx = student_avg.argmin()

subject_avg = ratings.mean(axis=0)

easiest_idx = subject_avg.argmax()
hardest_idx = subject_avg.argmin()

stip = 5000
winners = np.where(student_avg >= 3.5)[0]
if len(winners) > 0:
    stipend_per_student = stip / len(winners)
else:
    stipend_per_student = 0

print(f"\nКоличество студентов: {students}")
print(f"Количество предметов: {subjects}")
print(f"Предметы: {', '.join(subjects_name)}")

print("\nМатрица оценок (студенты x предметы):")
print(ratings)

print("\nСредний балл каждого студента:")
i = 1
for avg in student_avg:
    print(f"  Студент {i}: {avg:.2f}")
    i += 1

print("\nЛучший студент:")
print(f"  №{best_idx + 1} — средний балл {student_avg[best_idx]:.2f}")

print("\nХудший студент:")
print(f"  №{worst_idx + 1} — средний балл {student_avg[worst_idx]:.2f}")

print("\nСредний балл по каждому предмету:")
i = 0
for avg in subject_avg:
    print(f"  {subjects_name[i]}: {avg:.2f}")
    i += 1

print("\nСамый простой предмет:")
print(f"  {subjects_name[easiest_idx]} — средний балл {subject_avg[easiest_idx]:.2f}")

print("\nСамый сложный предмет:")
print(f"  {subjects_name[hardest_idx]} — средний балл {subject_avg[hardest_idx]:.2f}")

print(f"  Фонд: {stip:,} руб.")
print(f"  Порог: средний балл >= 3.5")
if len(winners) > 0:
    print(f"  Получателей: {len(winners)}")
    print(f"  Номера студентов: {[int(i + 1) for i in winners]}")
    print(f"  Стипендия каждому: {stipend_per_student:.2f} руб.")
else:
    print("  Фонд не распределён, нет студентов прошедших порог")