def total_salary(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            total = 0
            count = 0
            for el in file:
                parts = el.strip().split(',')
                if len(parts) < 2:
                    continue
                total += float(parts[1])
                count += 1
            if count == 0:
                print('Немає рядків для обліку')
                return 0, 0
            average_income = total / count
        return total, average_income
    except FileNotFoundError:
        print('Файл не знайдено')
        return 0, 0
    except ValueError:
        print('Неправильний формат запису даних!')
        return 0, 0
    except UnicodeDecodeError:
        print('Ваш файл має інше кодування або биті байти (необхідне кодування: "utf-8")')
        return 0, 0

print(total_salary('text_first.txt'))

