# Удаление фона

Веб-сервис для удаления фона с фото. Загружается картинка — на выходе PNG с прозрачным фоном.

Фронт на Streamlit, под капотом модель BEN2.

## Запуск

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Первый запуск скачает веса BEN2 с Hugging Face (~400 МБ), дальше берутся из кэша. GPU не обязателен, но на CPU обработка идёт медленнее.

## Как пользоваться

1. Загрузить фото (jpg / png / webp).
2. Нажать «Удалить фон».
3. Скачать результат кнопкой «Скачать PNG».

## Структура

```
app.py            # Streamlit-интерфейс
remover/
  model.py        # обёртка над BEN2
requirements.txt
RESEARCH.md       # обзор подходов и выбор модели
```

## Заметки

- `REFINE_EDGES` в `remover/model.py` включает доводку краёв (волосы и т.п.). Чуть медленнее — если нужно быстрее, `False`.
- Про выбор именно BEN2 и сравнение с другими моделями — в [RESEARCH.md](RESEARCH.md).