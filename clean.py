# %%
import pandas as pd
import re
import datetime as dt

import pandas as pd

# Показывать все строки
pd.set_option("display.max_rows", None)
# Показывать все столбцы
pd.set_option("display.max_columns", None)
# Не обрезать длинный текст в ячейках
pd.set_option("display.max_colwidth", None)


df_raw_log = pd.read_csv("logistics.csv")
df_raw_sale = pd.read_csv("sales.csv")
df_raw_prod = pd.read_csv("production.csv")

# %%

df_raw_log["distance_km"] = df_raw_log["distance_km"].fillna(0).astype(int)
df_raw_log["cargo_weight_tonnes"]

# %% Блок функций

def cwt(str_cwt):
    cwt_str = re.search(r"\d+", str_cwt)
    if cwt_str:
        return int(cwt_str.group())
    else:
        return None


def is_null(string: str) -> str | None:
    pass


# -------- Количество ячеек в столбцах с пробелами по сторонам от текста
def check_spaces(dataframe: pd.DataFrame) -> dict:
    """Возвращает словарь с именами колонок в качестве ключей и кол-ва ячеек, в которых есть пробелы в начале и в конце строки в качестве значений

    Args:
        dataframe (pd.DataFrame): Датафрейм для анализа

    Returns:
        dict: словарь с именами колонок и кол-вом ячеек, в которых есть пробелы по сторонам
    """

    dict_output = {}

    def check_cell_spaces(cell_string: str) -> bool:
        if not isinstance(cell_string, str):
            return False
        return True if len(cell_string) > len(cell_string.strip()) else False

    for column in dataframe.columns:
        dict_output[column] = dataframe[column].map(check_cell_spaces).sum()
    return dict_output

def del_spaces(cell_string: str) -> str:
    pass


# -------- Кроме букв английского алфавита
def check_except_english(dataframe: pd.DataFrame, with_digits: bool = False) -> dict:

    dict_output = {}

    def except_for_english(cell_string) -> bool:
        """Возвращает кол-во символов, которые не включены в английский алфавит

        Args:
            cell_string ([type]): строка для проверки
        """

        count_letters = 0
        if not isinstance(cell_string, str):
            return False
        pattern = r'[a-z\d ]' if with_digits else r'[a-z ]'
        lst_words = re.findall(pattern, cell_string.strip().lower())

        if not lst_words:
            return False
        for i in lst_words:
            count_letters += len(i)
        return len(cell_string) - count_letters

    for column in dataframe.columns:
        dict_output[column] = dataframe[column].map(except_for_english).sum()
    return dict_output

# %%

# df_raw_log["cargo_weight_tonnes"] = df_raw_log["cargo_weight_tonnes"].map(cwt)

# df_raw_log["departure_date"] = pd.to_datetime(df_raw_log["departure_date"])
# df_raw_log["arrival_date"] = pd.to_datetime(df_raw_log["arrival_date"])
# df_raw_log.dtypes


strips = check_spaces(df_raw_sale)
exc_engl = check_except_english(df_raw_log)

dict_stats = {
    "strips": strips,
    # 'empty': empty,
    "except_ea": exc_engl
}

for col_name, dict_stat in dict_stats.items():
    print('\n', '---', col_name, '---', '\n')
    for stat, value in dict_stat.items():
        print(stat, '-', value)


df_raw_log[df_raw_log.duplicated(keep=False)]

# %%
