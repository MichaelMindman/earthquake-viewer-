# table_model.py
# Date: 17.12.26 

from PySide6.QtCore import Qt, QAbstractTableModel, QModelIndex
from PySide6.QtGui import QColor


class CustomTableModel(QAbstractTableModel):
    """ Class for working with data model """

    def __init__(self, data=None):
        QAbstractTableModel.__init__(self)
        self.load_data(data)

    # Method: load data (from .csv)
    def load_data(self, data):
        self.input_dates = data[0].values
        self.input_magnitudes = data[1].values

        self.column_count = 2
        self.row_count = len(self.input_magnitudes)

    # Method: return counte rows
    def rowCount(self, parent=QModelIndex()):
        return self.row_count

    # Method: return counte colums
    def columnCount(self, parent=QModelIndex()):
        return self.column_count

    # Method: view header name for column if date
    def headerData(self, section, orientation, role):
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        if orientation == Qt.Orientation.Horizontal:
            return ("Date", "Magnitude")[section]
        else:
            return f"{section}"

    # Method: formatting time (micro second), magnitude
    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        column = index.column()
        row = index.row()

        if role == Qt.ItemDataRole.DisplayRole:
            if column == 0:
                date = self.input_dates[row].toPython()
                return str(date)[:-3]
            elif column == 1:
                magnitude = self.input_magnitudes[row]
                return f"{magnitude:.2f}"
        elif role == Qt.ItemDataRole.BackgroundRole:
            return QColor(Qt.GlobalColor.white)
        elif role == Qt.ItemDataRole.TextAlignmentRole:
            return Qt.AlignmentFlag.AlignRight

        return None