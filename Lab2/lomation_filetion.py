import pandas as pd
import numpy as np

def introduce_missing_values(df, fraction_missing=0.05):
    """
    Выборочно удаляет (заменяет на NaN) заданную долю случайных данных
    из КАЖДОЙ колонки датафрейма.

    Аргументы:
    df (pd.DataFrame): Исходный датафрейм.
    fraction_missing (float): Доля данных (от 0 до 1), которую нужно
                              случайно удалить из каждой колонки. По умолчанию 0.05 (5%).

    Возвращает:
    pd.DataFrame: Новый датафрейм с пропущенными значениями (NaN).
    """

    # Создаем КОПИЮ датафрейма, чтобы не изменять исходный
    df_missing = df.copy()

    # Итерируемся по каждой колонке в датафрейме
    for column in df_missing.columns:
        # 1. Вычисляем количество значений, которое нужно удалить (5% от длины колонки)
        n_rows = len(df_missing)
        n_missing = int(n_rows * fraction_missing)

        # 2. Случайно выбираем n_missing индексов (строк) для текущей колонки
        # np.random.choice() выбирает случайные элементы из заданного массива (range(n_rows))
        # replace=False гарантирует, что один и тот же индекс не будет выбран дважды
        missing_indices = np.random.choice(
            range(n_rows),
            size=n_missing,
            replace=False
        )

        # 3. Заменяем значения в выбранных индексах на np.nan
        df_missing.loc[missing_indices, column] = np.nan

    return df_missing

# --- Пример использования с загруженным Вами файлом ---

# Загрузка вашего файла (обратите внимание на разделитель ';')
try:
    df_wine = pd.read_csv(
        "winequality-white.csv",
        delimiter=";"
    )

    print("✅ Исходный датафрейм (первые 5 строк):")
    print(df_wine.head())
    print("-" * 30)

    # Применяем функцию для удаления 5% данных
    df_wine_missing = introduce_missing_values(df_wine, fraction_missing=0.05)

    print("✅ Датафрейм с пропущенными значениями (NaN):")
    print(df_wine_missing.head())
    print("-" * 30)

    # Проверка количества NaN в каждой колонке
    print("📈 Количество пропущенных значений (NaN) в каждой колонке:")
    print(df_wine_missing.isnull().sum())

except FileNotFoundError:
    print("❌ Файл 'winequality-white.csv' не найден. Убедитесь, что он загружен.")
except Exception as e:
    print(f"❌ Произошла ошибка при обработке файла: {e}")

