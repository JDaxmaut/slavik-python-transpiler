import sys
import re

# Великая Книга Перевода (Исправленная)
# Порядок важен! Сначала заменяем конструкции, потом отдельные слова

def prelozhiti(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            code = f.read()

        # Сначала заменяем :: на :
        code = re.sub(r'::', ':', code)
        
        # Заменяем слова по порядку (важно для избежания конфликтов)
        replacements = [
            # Логика и значения
            (r'\bистина\b', 'True'), (r'\bкривда\b', 'False'), (r'\bничтоже\b', 'None'),
            (r'\bда\b', 'and'), (r'\bлибо\b', 'or'), (r'\bне\b', 'not'),
            # Управление
            (r'\bаще\b', 'if'), (r'\bаще_ино\b', 'elif'), (r'\bиначе\b', 'else'),
            (r'\bдоколѣ\b', 'while'), (r'\bпокону\b', 'for'), (r'\bизъ\b', 'in'),
            (r'\bпрервати\b', 'break'), (r'\bдальше\b', 'continue'),
            # Структуры
            (r'\bдѣиство\b', 'def'), (r'\bродъ\b', 'class'), (r'\bяко\b', 'as'),
            (r'\bвозвѣстити\b', 'return'), (r'\bпризвати\b', 'import'), (r'\bотъ\b', 'from'),
            (r'\bсотворити\b', '__init__'),
            # Ошибки
            (r'\bиспытати\b', 'try'), (r'\bаще_смута\b', 'except'), (r'\bвъ_конеце\b', 'finally'),
            (r'\bвозроптати\b', 'raise'), (r'\bзаповѣдати\b', 'assert'),
            # Встроенные функции
            (r'\bмолвити\b', 'print'), (r'\bвопрошати\b', 'input'), (r'\bмѣра\b', 'len'),
            (r'\bрядъ\b', 'range'), (r'\bчисло\b', 'int'), (r'\bглаголъ\b', 'str'),
            (r'\bдробь\b', 'float'), (r'\bполкъ\b', 'list'), (r'\bкнига\b', 'dict'),
            (r'\bсоборъ\b', 'set'), (r'\bотворити\b', 'open'), (r'\bестество\b', 'type'),
            # Концовка блока и украшательства
            (r'\bкц\b', ''), (r'\bрекомое\b', '')
        ]

        for rus, py in replacements:
            code = re.sub(rus, py, code)

        # ВАЖНО: азъ -> self
        # 1. Замена азъ. на self. (везде где есть азъ.)
        code = re.sub(r'\bазъ\.', 'self.', code)
        # 2. Замена (азъ на (self (параметр функции)
        code = re.sub(r'\(\s*азъ\b', '(self', code)
        # 3. Замена , азъ на ,self (параметр после запятой)
        code = re.sub(r',\s*азъ\b', ',self', code)

        # Исполняем сие творение с правильным пространством имён
        namespace = {}
        exec(code, namespace)
    except Exception as e:
        print(f"Смута в коде случилась: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        prelozhiti(sys.argv[1])
    else:
        print("Боярин, укажи имя файла: python slavik.py test.py")

