# Earthquake Viewer

Учебный проект по [Qt for Python tutorial](https://doc.qt.io/qtforpython-6/tutorials/index.html):
визуализация данных о землетрясениях — таблица + график.

## Что использовано

- `QAbstractTableModel` + `QTableView` (Model/View, роли: `DisplayRole`,
  `BackgroundRole`, `TextAlignmentRole`)
- `QQuickWidget` + QML-компонент `GraphsView` (`QtGraphs`):
  `QLineSeries`, `QDateTimeAxis`, `QValueAxis`
- `QDateTime` / `QTimeZone`, парсинг UTC → локальное время
- pandas: фильтрация, `apply`, `.values`
- Композиция виджетов: `QHBoxLayout` с весами 1:4 (таблица : график)
- `setCentralWidget` (инъекция зависимости в `QMainWindow`)


## Запуск

```bash
pip install -r requirements.txt
python main.py --file all_day.csv

```markdown
![MainWindow](MainWindow.png)