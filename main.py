import pandas as pd

df = pd.read_excel('D:/OneDrive/Desktop/Тестовое.xlsx', sheet_name='Задание 2')

x = df.columns[0]

# фильтрация дат до 10-04-2023 включительно
filtered_df = df[df[x] < pd.to_datetime('2023-04-11')]

# фильтрация строк, удовлетворяющих требованиям в условии
fil = filtered_df[
    (filtered_df['ОбщаяСумма'] > 0) &
    (filtered_df['Себестоимость'] > 0)
]

# подчсчет наценок
result = fil.assign(
    ОбщаяНаценка=lambda z: z['ОбщаяСумма'] - z['Себестоимость'],
    ПроцентНаценки=lambda z: z['ОбщаяСумма'] - z['Себестоимость'] / z['Себестоимость'] * 100
)

# итоговая сортировка DataFrame
result['Металл'] = result['ТоварнаяГруппа'].str.startswith('СИ').map({
    True: 'Серебро',
    False: 'Золото'
})

final_result = result.groupby('Металл')['ПроцентНаценки'].mean().round(2)

print(final_result)