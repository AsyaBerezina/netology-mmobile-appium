# Инструкция по запуску Appium тестов

## 1. Подготовка окружения

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Установка Appium Server
```bash
npm install -g appium
npm install -g appium-uiautomator2-driver
```

### Установка Android SDK
Требуется Android SDK с платформой API 34. 

## 2. Подготовка приложения

Соберите и установите приложение на устройство/эмулятор:
```bash
./gradlew assembleDebug installDebug
```

## 3. Запуск тестов

1. Запустите Appium Server:
```bash
appium
```

2. Подключите устройство или запустите эмулятор

3. Запустите тесты:
```bash
pytest test_appium.py -v
```

## Что тестируют тесты

- `test_empty_and_blank_text_not_changed` - проверяет, что текст не меняется при пустом вводе и при вводе только пробелов
- `test_open_text_in_new_activity` - проверяет открытие текста в новой Activity
