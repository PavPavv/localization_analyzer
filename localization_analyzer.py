import string
import json
import pandas

"""
Программа анализирует директорию с файлами ключей локалей на китайском и русском в
формате JSON и определяет ключи, не имеющий перевода на китайский и их значение на русском
"""

print('Начинаю!\n')

eng_letters = list(string.ascii_lowercase)


j_files = [
    'common.json',
    'dashboard.json',
    'footer.json',
    'messages.json',
    'organization.json',
    'purchases.json',
    'registration-requests.json',
    'user.json'
]
cn_target_path = 'data/cn/'
ru_target_path = 'data/ru/'

# Пример результирующего массива, который затем должен быть переконвертирован в JSON
# и потом в XLSX. Или сразу в XLSX
# result_list = [
#     {
#         "file-name": "common.js",
#         "key": "name",
#         "ru-value": "Имя"
#     }
# ]

result_list = []

def check_cn_file(file_name):
    try:
        f = open(cn_target_path + file_name)
        data = json.load(f)
        
        for key in data:
            if data[key].strip():
                value_first_letter = data[key].strip().lower()[0]
                if value_first_letter in eng_letters:
                    prepared_item = {
                        "file-name": file_name,
                        "key": key,
                        "ru-value": ""
                    }
                    result_list.append(prepared_item)

        f.close()
    except:
        print(f'Ошибка чтения cn-файла: {file_name}')

def check_ru_file(file_name):
    try:
        f = open(ru_target_path + file_name)
        data = json.load(f)
        for result_item in result_list:
            target_key = result_item["key"]
            if target_key in data:
                result_item["ru-value"] = data[target_key]

        f.close()
    except:
        print('Ошибка чтения ru-файла')



def analyzer():
    for j_file in j_files:
        check_cn_file(j_file)
        check_ru_file(j_file)
    data_from_list = pandas.DataFrame.from_dict(result_list)
    data_from_list.to_excel('test.xlsx')
    print('Завершено!')

if __name__ == '__main__':
    analyzer();