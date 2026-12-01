# %% Импорты
import pandas as pd
import re
import datetime as dt
import rapidfuzz as rf

# Показывать все строки
pd.set_option("display.max_rows", None)
# Показывать все столбцы
pd.set_option("display.max_columns", None)
# Не обрезать длинный текст в ячейках
pd.set_option("display.max_colwidth", None)


df_raw_log = pd.read_csv("logistics.csv")
df_raw_sale = pd.read_csv("sales.csv")
df_raw_prod = pd.read_csv("production.csv")

# %% Блок неизменяемых переменных

COUNTRY = [
    "Peru",
    "Colombia",
    "Argentina",
    "Chile",
    "Brazil",
    "Ecuador",
]
NONE_VALUES = ["nan", " ", "none", "no data", "-"]

SCORE_COUNTRY = 80

dict_country = {}
for country in COUNTRY:
    dict_country[country] = country.strip().lower()

# %% Блок функций

def check_spaces(dataframe: pd.DataFrame) -> dict:
    """Определяет, есть ли строки, в которых есть пробелы по краям

    Args:
        dataframe (pd.DataFrame): Датафрейм для анализа

    Returns:
        dict: словарь с именами колонок и кол-вом ячеек, в которых есть пробелы по краям
    """

    dict_output = {}

    def check_cell_spaces(cell_string: str) -> bool:
        if not isinstance(cell_string, str):
            return False
        return True if len(cell_string) > len(cell_string.strip()) else False

    for column in dataframe.columns:
        dict_output[column] = dataframe[column].map(check_cell_spaces).sum()
    return dict_output


def check_except_english(dataframe: pd.DataFrame, with_digits: bool = False) -> dict:
    """Определяет, есть ли в колонках строки с не английскими буквами

    Args:
        dataframe (pd.DataFrame): датафрейм для анализа
        with_digits (bool, optional): нужно ли учитывать цифры в строке. Defaults to False.

    Returns:
        dict: словарь с кол-вом строк с не английскими буквами и названиями столбцов
    """

    dict_output = {}

    def except_for_english(cell_string) -> bool:
        """Возвращает кол-во символов, которые не включены в английский алфавит

        Args:
            cell_string ([type]): строка для проверки
        """

        count_letters = 0
        if not isinstance(cell_string, str):
            return False
        pattern = r"[a-z\d ]" if with_digits else r"[a-z ]"
        lst_words = re.findall(pattern, cell_string.strip().lower())

        if not lst_words:
            return False
        for i in lst_words:
            count_letters += len(i)
        return len(cell_string) - count_letters

    for column in dataframe.columns:
        dict_output[column] = dataframe[column].map(except_for_english).sum()
    return dict_output


def pull_digit(raw_string: str) -> int | None:
    """Вытаскивает цифры из строки и возвращает int

    Args:
        raw_string (str): строка с цифрами, которые нужно вытащить

    Returns:
        int | None: цифры или пусто
    """

    digit_string = re.search(r"\d+", raw_string)
    return int(digit_string.group()) if digit_string else None


def del_spaces(raw_string: str, with_digits: bool = False) -> str | None:
    """Удаляет пробелы внутри строки

    Args:
        raw_string (str): сырая строка для обработки
        with_digits (bool, optional): учитывать ли цифры в строке. Defaults to False.

    Returns:
        str | None: чистая строки или пусто
    """

    pattern = r"[a-z\d ]+" if with_digits else r"[a-z ]+"
    clean_string = re.findall(pattern=pattern, string=raw_string.strip().lower())
    return re.sub(r"\s+", " ", "".join(clean_string))


def is_null(string: str) -> str | None:
    return string is None or (isinstance(string, str) and string.lower() in NONE_VALUES)


def compare_countries(string: str) -> str | None:
    if not isinstance(string, str): return None
    match, score, _ = rf.process.extractOne(string.strip().lower(), dict_country.values())
    if score > SCORE_COUNTRY:
        return match.title()


# %%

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
