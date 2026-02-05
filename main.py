#basic struqtura aplikaciis fanjistvis. shemdeg ushualod awyoba da mere funcionireba. dizaini bolos.
#sami widget zemota nawilshi, damateba, washla, shenaxva, qvemota widgetshi iwereba da gaketebisas pwichkas wer dawkapebit.
#gvchirdeba widget, albat qline, button, h da v layout, applcation, message box shesabamisad import sys,  
#qlistwidget amogheba chamatebistvis
import sys
from PyQt6.QtWidgets import(
QPushButton, QWidget, QLineEdit, QMessageBox, QListWidget, QApplication, QVBoxLayout, QHBoxLayout
)
from PyQt6.QtGui import QTextCharFormat, QColor

class TodoList(QWidget):
    def __init__(self):
        super().__init__() #init-constructor, super edzaxis mshobels
        self.setWindowTitle("twin do list")
        self.setGeometry(400, 400, 300, 400) 
        self.setup_ui()

    def setup_ui(self):
        self.input=QLineEdit() 
        self.inputList=QListWidget()
        self.input.setPlaceholderText("enter text lazzy mf") #sanam weras daiwyebs userijk
         
        mainLayout=QVBoxLayout()
        buttonLayout=QHBoxLayout()

        self.addButton=QPushButton("add")
        self.delButton=QPushButton("shut")
        self.markButton=QPushButton("mark")
        
        self.addButton.clicked.connect(self.addTask)
        self.delButton.clicked.connect(self.dellTask)
        self.markButton.clicked.connect(self.markTask)

        buttonLayout.addWidget(self.addButton)
        buttonLayout.addWidget(self.delButton)
        buttonLayout.addWidget(self.markButton)

        mainLayout.addWidget(self.input)
        mainLayout.addLayout(buttonLayout)
        mainLayout.addWidget(self.inputList)

        self.setLayout(mainLayout)

    def addTask(self):
           task=self.input.text()
           if task:
               self.inputList.addItem(task)
               self.input.clear()
           else: 
                QMessageBox.warning(self, "warning", "enter task to add")
    def dellTask(self):
          selected=self.inputList.currentRow()
          if selected>=0:
            self.inputList.takeItem(selected)
          else:
              QMessageBox.warning(self, "warning", "select a task to delete")
    def markTask(self):
          selected=self.inputList.currentItem() 
          """problema:roca vacher marks mushaobs
            strikethrough da check mark,  
          feri  icvleba mxolod sxva itemze gadasvlisas"""
          if not selected:
              QMessageBox.warning(self, "Warning", "Select an item")
              return
          taskText = selected.text()
          if not taskText.endswith(" ✔"):
              selected.setText(taskText + " ✔")
          font = selected.font()
          font.setStrikeOut(True)
          selected.setFont(font)
          selected.setForeground(QColor("black"))
          self.inputList.viewport().update()


if __name__=="__main__":
    app=QApplication(sys.argv)
    window=TodoList()
    window.show()
    sys.exit(app.exec())
    """
todo:feris checvla roca acher marks, bug:feri icvleba magram mxolod sxva itemze gadasvlisas.

    """