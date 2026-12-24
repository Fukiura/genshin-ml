import ui
import utils
from PyQt6.QtCore import (
    Qt, QTimer
)

from PyQt6.QtGui import (
    QMouseEvent
)

from PyQt6.QtWidgets import (
    QLabel
)

in1: ui.CustomLineEdit | None = None
in2: ui.CustomLineEdit | None = None

def runButton_handler(self, e: QMouseEvent | None) -> None:
    if not (in1 and in2):
        raise Exception("Static variables, in1 and in2, are not initialized!")
    
    match e.button():
        case Qt.MouseButton.LeftButton:
            print(in1.editableText, in2.editableText)

    Status_runButton_handler(in1.editableText, in2.editableText)
ui.QSvgPlayButton.mousePressEvent = runButton_handler

def toggleStatus(self, whichStatus: QLabel, value: bool) -> None:
    if whichStatus.objectName() != "statusBox":
        raise Exception(f"{whichStatus} is not defined as statusBox")

    if value:
        whichStatus.setStyleSheet("background-color: lime;")
    else:
        whichStatus.setStyleSheet(None)
ui.UI.toggleStatus = toggleStatus

debugConsole: ui.DebugConsoleWidget | None = None
text_buffer = []
consolePrint_copy = utils.CustomPrints.consolePrint
def update_custom_print(msg: str) -> None:
    if debugConsole == None:
        raise Exception("Static variable, debug console, is not initialized!")

    if len(text_buffer) == 2:
        text_buffer[0] = text_buffer[1]
        text_buffer[1] = msg
    else:
        text_buffer.append(msg)

    debugConsole.logContent.editableText = "\n".join(text_buffer)
    consolePrint_copy(msg)
utils.CustomPrints.consolePrint = update_custom_print

# For genshin-pyqt6.py
def Status_runButton_handler(x: str, y: str) -> None:
    pass

# For genshin-pyqt6.py
def Status_loop() -> None:
    print("Hello")

def loopFunc(self) -> None:
    Status_loop()
ui.UI.loopFunc = loopFunc