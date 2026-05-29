import sys
import os
import PyQt5
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QIcon
from converter_ui import Ui_MainWindow
from currency_converter import CurrencyConverter


pyqt_path = os.path.dirname(PyQt5.__file__)
platform_path = os.path.join(pyqt_path, 'Qt5', 'plugins', 'platforms')
if os.path.exists(platform_path):
    os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = platform_path



class CurrencyConv(QtWidgets.QMainWindow):
    def __init__(self):
        super(CurrencyConv, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.init_UI()


    def init_UI(self):
        self.setWindowTitle('Конвертер валют') 
       
        
        self.ui.input_currency.setPlaceholderText('Из валюты:')
        self.ui.input_currency_2.setPlaceholderText('У меня есть:')
        self.ui.output_currency.setPlaceholderText('В валюту:')
        self.ui.output_sum.setPlaceholderText('Я получу:')        
        self.ui.pushButton.clicked.connect(self.converter)


    def converter(self):
        try:
            c = CurrencyConverter()
            in_cur = self.ui.input_currency.text().strip().upper()
            out_cur = self.ui.output_currency.text().strip().upper()
            amount = float(self.ui.input_currency_2.text())
            
            result = round(c.convert(amount, in_cur, out_cur), 2)
            self.ui.output_sum.setText(str(result))
        except Exception as e:
            self.ui.output_sum.setText("Ошибка ввода")
            print(e)


app = QtWidgets.QApplication(sys.argv)
application = CurrencyConv()
application.show()
sys.exit(app.exec())