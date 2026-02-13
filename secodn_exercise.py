def get_cats_info(path):
    try:
        with open(path, 'r', encoding='utf-8') as file:
            all_information = []
            for line in file:
                parts = line.strip().split(',')
                if len(parts) != 3:
                    continue
                age_str = parts[2].strip()
                if age_str == '':
                    age_value = None
                else:
                    age_value = int(age_str)
                info_list = {'id' : parts[0].strip(), 'name' : parts[1].strip(), 'age' : age_value}
                all_information.append(info_list)
            return all_information
    except ValueError:
        print('Формат запису даних неправильний')
        return None
    except UnicodeDecodeError:
        print('Ваш файл має інше кодування або биті байти (необхідне кодування: "utf-8")')
        return None
    except FileNotFoundError:
        print('Файл не знайдено')
        return None

print(get_cats_info('text_second.txt')) 