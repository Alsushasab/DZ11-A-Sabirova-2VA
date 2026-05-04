import re

# ЗАДАНИЕ 1
text_groups = "В группе ПИН-231 учатся 19 студентов. В группе ПИН-232 — 22 студента."
found_groups = re.findall(r'[А-ЯЁa-zA-Z0-9]+-\d+', text_groups)
print(f"Группы: {found_groups}")

# ЗАДАНИЕ 2
user_phone = input("Введите номер телефона: ")
if re.match(r'^\+7-\d{3}-\d{3}-\d{2}-\d{2}$', user_phone):
    print("✅ Верно")
else:
    print("❌ Ошибка")

# ЗАДАНИЕ 3
dirty_text = "Это плохое слово"
clean_text = re.sub(r'плохое', '[ЦЕНЗУРА]', dirty_text)
print(clean_text)