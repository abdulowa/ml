# Прогноз месячных продаж

Прогнозируем продажи 1 656 товаров на декабрь 2021 года, январь и февраль 2022 года. Результат на открытой части Kaggle — **WAPE 0,33559**.

[Открыть блокнот с графиками](project.ipynb) · [Посмотреть прогноз](submission.csv) · [Прочитать отчёт](REPORT.md)

## 1. Как открыть проект

Для запуска нужны [Git](https://git-scm.com/downloads) и [Python](https://www.python.org/downloads/) версии 3.12, 3.13 или 3.14.

Откройте терминал в папке, куда хотите скачать проект. Склонируйте репозиторий и перейдите в созданную папку.

```bash
git clone https://github.com/abdulowa/ml_project.git
cd ml_project
```

Откройте папку `ml_project` в VS Code или другом редакторе. Все следующие команды выполняйте в терминале из этой папки. В ней должны быть файлы `project.ipynb`, `run.py` и `requirements.txt`.

## 2. Виртуальное окружение

Выберите свою систему. Первая команда показывает версию Python, вторая создаёт окружение, третья его активирует.

**Windows (PowerShell)**

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS и Linux**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

Если в Ubuntu не установлен модуль `venv`, выполните команды ниже, затем повторите создание и активацию окружения.

```bash
sudo apt update
sudo apt install python3-venv
```

## 3. Установка зависимостей

В том же терминале установите библиотеки из `requirements.txt`.

```bash
python -m pip install -r requirements.txt
```

## 4. Данные

Скачайте файлы со [страницы соревнования на Kaggle](https://www.kaggle.com/competitions/utmn-sku-sales-forecast-2026/data). Для скачивания нужен доступ к соревнованию.

Создайте папку `data` рядом с `run.py`.

```bash
mkdir data
```

Распакуйте архив и положите в `data` три файла.

- `train.csv` — история продаж с января 2019 года по ноябрь 2021 года.
- `test.csv` — товары и месяцы, для которых нужен прогноз.
- `sample_submission.csv` — образец ответа для Kaggle.

Файл `evaluate_sku.py` можно добавить в эту же папку для отдельной проверки метрик. В блокноте WAPE и MASE рассчитываются самостоятельно.

## 5. Запуск проекта

Выберите один из двух способов.

### Запустить весь проект из терминала

```bash
python run.py
```

Скрипт выполнит все ячейки и сохранит блокнот с результатами в `project.executed.ipynb`.

### Открыть блокнот в JupyterLab

При первом запуске установите JupyterLab в активированное окружение.

```bash
python -m pip install jupyterlab
```

Запустите JupyterLab.

```bash
python -m jupyter lab
```

1. Если браузер не открылся автоматически, перейдите по ссылке из терминала.
2. Откройте `project.ipynb` и нажмите **Run → Run All Cells**, чтобы выполнить все ячейки сверху вниз.
3. После завершения расчёта для остановки JupyterLab нажмите **Ctrl + C** в терминале и подтвердите выход.

## 6. Результат

Основные файлы после запуска остаются в папке проекта.

- `submission.csv` — 4 968 прогнозов для Kaggle со столбцами `id` и `prediction`.
- `validation_results.csv` — сравнение моделей за четыре сезона.
- `monthly_results.csv` — результаты проверки на 11 дополнительных датах.
