password=input(f"Введите пароль:")
spec_symb=['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/',':', ';', '<', '=', '>', '?', '@']
has_spec=False
has_digit=False
has_letter=False
for i in password:
    if i in spec_symb:
        has_spec=True
    elif i.isdigit():
        has_digit=True
    elif i.isalpha():
        has_letter=True
if len(password)<=16:
    print(f"Слишком короткий пароль")
elif has_spec and has_digit and has_letter:
    print(f"Надежный пароль")
elif (has_spec and has_digit) or (has_letter and has_spec) or (has_digit and has_letter):
    print(f"Нормальный пароль")
else:
    print(f"Слабый пароль")