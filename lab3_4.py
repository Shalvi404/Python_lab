
import pandas as pd
import numpy as np
import plotly.express as px

df = pd.read_csv('belarus_economy_monthly_2016_2026.csv', parse_dates=['date'])
df = df.sort_values('date').reset_index(drop=True)

print("\nТипы данных:")
print(df.dtypes)

print("\nОписательная статистика:")
print(df.describe().round(2))

print("\nПропуски по столбцам:")
print(df.isna().sum())

for col in df.columns:
    if df[col].isna().any():
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna(df[col].mode()[0])

before = len(df)
df = df.drop_duplicates()
print(f"\nУдалено дубликатов: {before - len(df)}")

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
corr = df[numeric_cols].corr()

fig_corr = px.imshow(
    corr,
    text_auto='.2f',
    color_continuous_scale='RdBu_r',
    zmin=-1, zmax=1,
    title='Матрица корреляций числовых признаков'
)
fig_corr.update_layout(width=1000, height=900)
fig_corr.show()

# Реальная зарплата в долларах (номинальная / средний курс USD)
df['wage_usd'] = df['wage_nominal_byn'] / df['usd_byn_avg']

# Категориальный признак — год
df['year'] = df['date'].dt.year

print(df[['date', 'wage_nominal_byn', 'usd_byn_avg', 'wage_usd', 'year']].head())


summary = (
    df.groupby('year')['wage_usd']
      .agg(count='count', mean='mean', median='median')
      .reset_index()
)
summary = summary.round(2)
print("Сводная таблица по годам")
print(summary)


filtered = df[df['year'] >= 2020]

top5 = filtered.nlargest(5, 'wage_usd')[['date', 'year', 'wage_usd']]
bottom5 = filtered.nsmallest(5, 'wage_usd')[['date', 'year', 'wage_usd']]

print("\n5 лучших месяцев по wage_usd")
print(top5.to_string(index=False))
print("\n5 худших месяцев по wage_usd")
print(bottom5.to_string(index=False))

fig_bar = px.bar(
    summary, x='year', y='mean',
    text_auto='.2f',
    title='Средняя зарплата в USD по годам',
    labels={'year': 'Год', 'mean': 'Средняя зарплата, USD'},
    color='mean',
    color_continuous_scale='Blues'
)
fig_bar.update_traces(textposition='outside')
fig_bar.update_layout(uniformtext_minsize=8, uniformtext_mode='hide')
fig_bar.show()

fig_box = px.box(
    df, x='year', y='wage_usd',
    title='Распределение зарплаты в USD по годам (разброс и медиана)',
    labels={'year': 'Год', 'wage_usd': 'Зарплата, USD'}
)
fig_box.show()

fig_line = px.line(
    df, x='date', y='wage_usd',
    title='Динамика зарплаты в USD по месяцам',
    labels={'date': 'Дата', 'wage_usd': 'Зарплата, USD'}
)
fig_line.show()

fig_scatter = px.scatter(
    df, x='usd_byn_avg', y='brent_avg',
    title='Корреляция: курс USD/BYN vs цена нефти Brent',
    labels={'usd_byn_avg': 'Курс USD/BYN', 'brent_avg': 'Нефть Brent, USD'}
)
fig_scatter.show()

pivot = df.pivot_table(index='year', columns=df['date'].dt.month,
                       values='wage_usd', aggfunc='mean')
pivot = pivot.round(2)

fig_heat = px.imshow(
    pivot,
    text_auto='.1f',
    color_continuous_scale='YlOrRd',
    title='Тепловая карта: зарплата в USD по годам и месяцам',
    labels={'x': 'Месяц', 'y': 'Год', 'color': 'USD'}
)
fig_heat.show()