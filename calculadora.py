
import sys
import ctypes

# Define o App ID do Windows (ANTES de criar o app)
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
    "calculadora.pyside6.app"
)

from display import Display
from info import Info
from main import MainWindow
from PySide6.QtWidgets import QApplication, QLabel
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication
from variables import WINDOW_ICON_PATH
from style import setupTheme
from buttons import Button, ButtonsGrid


if __name__ == '__main__':
    # Cria a aplicação
    app = QApplication(sys.argv)
    setupTheme(app)
    
   
    window = MainWindow()


    
    # Define o ícone
    icon = QIcon(str(WINDOW_ICON_PATH))
    window.setWindowIcon(icon)
    app.setWindowIcon(icon)

    #info
    info = Info('MATEUS NETO')
    window.addToVLayout(info)

    # Display
    display = Display()
    window.addToVLayout(display)
    display.setFocus()

    #Grid
    buttonsGrid = ButtonsGrid(display, info, window)
    
    window.v_layout.addLayout(buttonsGrid)

    # Button
    
    # Executa tudo
    window.adjustFixedSize()
    window.show()
     
    app.exec()
  
    