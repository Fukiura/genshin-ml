import ui
from PyQt6.QtCore import (
    Qt, QTimer
)

from PyQt6.QtGui import (
    QMouseEvent
)

from PyQt6.QtWidgets import (
    QLabel
)

in1: ui.CustomLineEdit = None
in2: ui.CustomLineEdit = None

def toggleStatus(self, whichStatus: QLabel, value: bool) -> None:
    if whichStatus.objectName() != "statusBox":
        raise Exception(f"{whichStatus} is not defined as statusBox")

    if value:
        whichStatus.setStyleSheet("background-color: lime;")
    else:
        whichStatus.setStyleSheet(None)
ui.UI.toggleStatus = toggleStatus

# For genshin-pyqt6.py
def Status_runButton_handler(x: str, y: str) -> None:
    pass

# For genshin-pyqt6.py
def Status_loop() -> None:
    print("Hello")

def loopFunc(self) -> None:
    Status_loop()
ui.UI.loopFunc = loopFunc

def runButton_handler(self, e: QMouseEvent | None) -> None:
    if not (in1 and in2):
        raise Exception("in1 and in2 is not initialized!")
    
    match e.button():
        case Qt.MouseButton.LeftButton:
            print(in1.editableText, in2.editableText)

    Status_runButton_handler(in1.editableText, in2.editableText)
ui.QSvgPlayButton.mousePressEvent = runButton_handler