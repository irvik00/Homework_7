import requests
from datetime import datetime, timezone, timedelta

# ============================
# ЗАДАНИЕ 1: Получение данных из JSONPlaceholder
# ============================

print("=" * 50)
print("ЗАДАНИЕ 1: Получение данных из JSONPlaceholder")
print("=" * 50)

def get_posts_from_jsonplaceholder():
    """Получение постов из JSONPlaceholder API"""
    try:
        # Отправляем GET-запрос к API
        url = "https://jsonplaceholder.typicode.com/posts"
        response = requests.get(url)
        response.raise_for_status()
        
        # Преобразуем ответ в JSON
        posts = response.json()
        
        # Выводим первые 5 постов
        print(f"\nПервые 5 постов из JSONPlaceholder:\n")
        
        for i in range(min(5, len(posts))):
            post = posts[i]
            print(f"Пост #{i+1}:")
            print(f"Заголовок: {post['title']}")
            print(f"Текст: {post['body'][:100]}...")
            print("-" * 40)
        
        print(f"✅ Успешно получено {len(posts)} постов (показано первых 5)")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Ошибка при получении данных: {e}")
        return False

# ============================
# ЗАДАНИЕ 2: Работа с OpenWeather API
# ============================

print("\n" + "=" * 50)
print("ЗАДАНИЕ 2: Получение данных о погоде из OpenWeather")
print("=" * 50)

def get_weather_from_openweather():
    """Получение данных о погоде из OpenWeather API"""
    
    # ВАШ API КЛЮЧ ОТ OPENWEATHER
    API_KEY = "6592dc3305704bfb6bf6fda5405f0f3c"
    
    try:
        # Запрашиваем город у пользователя
        city = input("\nВведите название города: ").strip()
        
        if not city:
            print("❌ Название города не может быть пустым!")
            return False
        
        # ШАГ 1: Получаем координаты города через Geocoding API
        print(f"\n⌛ Ищем координаты для города: {city}...")
        
        geocoding_url = "http://api.openweathermap.org/geo/1.0/direct"
        geocoding_params = {
            "q": city,
            "limit": 1,
            "appid": API_KEY
        }
        
        geocoding_response = requests.get(geocoding_url, params=geocoding_params)
        geocoding_response.raise_for_status()
        
        location_data = geocoding_response.json()
        
        if not location_data:
            print(f"❌ Город '{city}' не найден.")
            return False
        
        # Извлекаем координаты
        lat = location_data[0]["lat"]
        lon = location_data[0]["lon"]
        city_name = location_data[0]["name"]
        country = location_data[0].get("country", "N/A")
        
        print(f"✅ Найдены координаты: {city_name}, {country} (широта: {lat}, долгота: {lon})")
        
        # ШАГ 2: Получаем погоду через Weather API 2.5
        print(f"⌛ Запрашиваем данные о погоде...")
        
        weather_url = "https://api.openweathermap.org/data/2.5/weather"
        weather_params = {
            "lat": lat,
            "lon": lon,
            "appid": API_KEY,
            "units": "metric",
            "lang": "ru"
        }
        
        weather_response = requests.get(weather_url, params=weather_params)
        weather_response.raise_for_status()
        
        weather_data = weather_response.json()
        
        # Извлекаем данные о текущей погоде
        main_data = weather_data["main"]
        temp = main_data["temp"]
        feels_like = main_data["feels_like"]
        humidity = main_data["humidity"]
        pressure = main_data["pressure"]
        
        wind_speed = weather_data["wind"]["speed"]
        weather_description = weather_data["weather"][0]["description"].capitalize()
        
        # Выводим основной результат
        print(f"\n✅ Погода в {city_name}, {country}:")
        print(f"🌡  Температура: {temp}°C")
        print(f"🌡  Ощущается как: {feels_like}°C")
        print(f"📝 Описание: {weather_description}")
        print(f"💧 Влажность: {humidity}%")
        print(f"📊 Давление: {pressure} гПа")
        print(f"🌬  Скорость ветра: {wind_speed} м/с")
        
        # Облачность
        if "clouds" in weather_data:
            print(f"☁️  Облачность: {weather_data['clouds']['all']}%")
        
        # Видимость
        if "visibility" in weather_data:
            visibility_km = weather_data["visibility"] / 1000
            print(f"👁️  Видимость: {visibility_km:.1f} км")
        
        # Время восхода и заката с ПРАВИЛЬНОЙ обработкой временных зон
        if "sys" in weather_data and "sunrise" in weather_data["sys"]:
            # Получаем временную зону (смещение в секундах от UTC)
            timezone_offset = weather_data.get("timezone", 0)
            
            # Создаем объект временной зоны
            tz = timezone(timedelta(seconds=timezone_offset))
            
            # Время в UTC (из API)
            sunrise_utc = weather_data["sys"]["sunrise"]
            sunset_utc = weather_data["sys"]["sunset"]
            dt_utc = weather_data.get("dt", 0)
            
            # Создаем datetime объекты в UTC
            sunrise_dt_utc = datetime.fromtimestamp(sunrise_utc, tz=timezone.utc)
            sunset_dt_utc = datetime.fromtimestamp(sunset_utc, tz=timezone.utc)
            current_dt_utc = datetime.fromtimestamp(dt_utc, tz=timezone.utc)
            
            # Конвертируем в местное время города
            sunrise_local = sunrise_dt_utc.astimezone(tz)
            sunset_local = sunset_dt_utc.astimezone(tz)
            current_local = current_dt_utc.astimezone(tz)
            
            # Форматируем время
            sunrise_time = sunrise_local.strftime('%H:%M')
            sunset_time = sunset_local.strftime('%H:%M')
            current_time_str = current_local.strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"🕐 Местное время в городе: {current_time_str}")
            print(f"🌅 Восход: {sunrise_time}")
            print(f"🌇 Закат: {sunset_time}")
            
            # Показываем временную зону
            hours_offset = timezone_offset / 3600
            timezone_str = f"UTC{'+' if hours_offset >= 0 else ''}{hours_offset:.0f}"
            if hours_offset % 1 != 0:
                timezone_str = f"UTC{'+' if hours_offset >= 0 else ''}{hours_offset:.1f}"
            print(f"🌍 Временная зона города: {timezone_str}")
        
        return True
        
    except requests.exceptions.HTTPError as e:
        if 'geocoding_response' in locals() and geocoding_response.status_code == 401:
            print("❌ Неверный API ключ в Geocoding API. Проверьте ваш ключ.")
        elif 'weather_response' in locals() and weather_response.status_code == 401:
            print("❌ Неверный API ключ в Weather API. Проверьте ваш ключ.")
        elif 'geocoding_response' in locals() and geocoding_response.status_code == 404:
            print("❌ Город не найден. Проверьте название.")
        elif 'geocoding_response' in locals() and geocoding_response.status_code == 429 or ('weather_response' in locals() and weather_response.status_code == 429):
            print("❌ Превышен лимит запросов. Попробуйте позже.")
        else:
            print(f"❌ HTTP ошибка: {e}")
        return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Ошибка соединения: {e}")
        return False
    except KeyError as e:
        print(f"❌ Ошибка при обработке данных: не найден ключ {e}")
        return False
    except IndexError:
        print("❌ Не удалось получить координаты для указанного города.")
        return False
    except Exception as e:
        print(f"❌ Неизвестная ошибка: {e}")
        return False

# ============================
# ОСНОВНАЯ ЧАСТЬ ПРОГРАММЫ
# ============================

def main():
    """Основная функция выполнения заданий"""
    
    # Выполняем Задание 1
    task1_success = get_posts_from_jsonplaceholder()
    
    # Выполняем Задание 2
    task2_success = get_weather_from_openweather()
    
    # Итоговый отчет
    print("\n" + "=" * 50)
    print("ИТОГ ВЫПОЛНЕНИЯ:")
    print("=" * 50)
    print(f"Задание 1: {'✅ ВЫПОЛНЕНО' if task1_success else '❌ НЕ ВЫПОЛНЕНО'}")
    print(f"Задание 2: {'✅ ВЫПОЛНЕНО' if task2_success else '❌ НЕ ВЫПОЛНЕНО'}")

# Запуск программы
if __name__ == "__main__":
    main()
