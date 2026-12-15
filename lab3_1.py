import requests
from bs4 import BeautifulSoup
import re
from statistics import mean


def parse_relax_kino():
    url = "https://afisha.relax.by/kino/minsk/"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(url,headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Ошибка при загрузке: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')

    cards = soup.find_all('div', class_="schedule__item")

    if not cards:
        print("Карточки не найдены")
        return

    events = []

    for card in cards:
        title_tag = card.find('a', string=True)
        if not title_tag:
            continue
        name = title_tag.text.strip()

        time_tag = card.find('div', class_='schedule__time')
        time_str = time_tag.text.strip() if time_tag else "Не указано"

        price = 0
        for tag in card.find_all(['div', 'span']):
            text = tag.text.strip()
            if "руб" in text:
                digits = re.findall(r'\d+', text)
                if digits:
                    price = int(digits[0])
                    break

        if price == 0:
            continue

        #Место проведения
        place_tags = card.find_all('a', string=True)
        place = place_tags[-1].text.strip() if place_tags else "Не указано"

        events.append({
            "name": name,
            "time": time_str,
            "place": place,
            "price": price,
        })

    if not events:
        print("Не удалось извлечь данные о ценах.")
        return

    prices = [e['price'] for e in events]

    min_price = min(prices)
    max_price = max(prices)
    avg_price = mean(prices)

    places_count = {}
    for e in events:
        places_count[e['place']] = places_count.get(e['place'], 0) + 1
    busiest_place = max(places_count, key=places_count.get)

    most_expensive = max(events, key=lambda x: x['price'])
    cheapest = min(events, key=lambda x: x['price'])

    print(f"Всего найдено сеансов: {len(events)}")
    print(f"Минимальная стоимость билета: {min_price} руб. ({cheapest['name']})")
    print(f"Максимальная стоимость билета: {max_price} руб. ({most_expensive['name']})")
    print(f"Средняя стоимость билета: {avg_price:.2f} руб.")
    print(f"Самая загруженная площадка: {busiest_place} (сеансов: {places_count[busiest_place]})")

    with open("afisha_minsk.txt", "w", encoding="utf-8") as f:
        for e in events:
            f.write(f"{e['name']} | {e['time']} | {e['place']} | {e['price']} руб.\n")

parse_relax_kino()