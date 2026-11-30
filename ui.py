import os
import FCSSParser
from PyQt6.QtCore import (
    Qt, QPropertyAnimation, QTimer,
    QEvent,
    QRect, QPoint,
    QSize, QMargins
)
from PyQt6.QtGui import (
    QEnterEvent, QFocusEvent, QMouseEvent, QShowEvent, QContextMenuEvent,
    QFontDatabase,
    QPainter, QIcon
)
from PyQt6.QtSvgWidgets import QSvgWidget
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QGraphicsOpacityEffect,
    QLabel, QPushButton, QWidget, QLineEdit, QTextEdit,
    QStyle, QVBoxLayout, QHBoxLayout, QGridLayout, QStackedLayout,
    QSizePolicy
)

assetsFolder = "assets/"

'''
CSS variables applied over main.qcss
'''
controlMenuBg: FCSSParser.Var[str] = FCSSParser.Var("controlMenuBg", "#302E2F")
controlMenu_titleBar_boxColor: FCSSParser.Var[str] = FCSSParser.Var("titleBar_boxColor", "#414042")
controlMenu_titleBar_textColor: FCSSParser.Var[str] = FCSSParser.Var("titleBar_textColor", "#4d4d4d")
mainMenuBg: FCSSParser.Var[str] = FCSSParser.Var("mainMenuBg", "#3D3D3D")
inputBg: FCSSParser.Var[str] = FCSSParser.Var("inputBg", "#444545")
input_placeholderColor: FCSSParser.Var[str] = FCSSParser.Var("input_placeholderColor", "#545554")
statusBg: FCSSParser.Var[str] = FCSSParser.Var("statusBg", "#444545")
globalMargin: QMargins = QMargins(0, 0, 0, 0)

'''
Program-customizable variables modifying qwidgets' properties
'''
programTitle: str = "focarina-ML"
programControlBarSize: QSize = QSize(300, 30)
programSize: QSize = QSize(400, 400)

menuSize: QSize = QSize(300, 250)
menu_inputSize: QSize = QSize(254, 33)

titleBarSize: QSize = QSize(int(programControlBarSize.width() * 0.5), int(programControlBarSize.height() * 0.8))
controlpanelBarSize: QSize = QSize(int(programControlBarSize.width() * 0.3), programControlBarSize.height())
controlpanel_dragBoxSizeHint: QSize = QSize(10, 24) 
controlpanel_buttonsPadding: QMargins = QMargins(5, 0, 5, 0)
controlpanel_buttonsSpacing: int = 3
controlpanel_buttonsSizeHint: QSize = QSize(24, 24)

statusPanelPadding: int = 10
statusPanelSize: QSize = QSize(77 + statusPanelPadding, 64 + statusPanelPadding)
statusBoxSize: QSize = QSize(16, 16)

debugConsoleSize: QSize = QSize(257, 24)

class UI:
    _staticApp: QApplication | None = None
    _staticFrame: QCustomMainWindow | None = None

    def __init__(self):
        self.__app = QApplication([])
        UI._staticApp = self.__app

        with open("styles/main.qcss") as style:
            self.__app.setStyleSheet(FCSSParser.StyleSheet.replaceVars(style.read()))

        QFontDatabase.addApplicationFont("assets/fonts/zhcn.ttf")

        self.__frame = QCustomMainWindow()
        self.__frame.show()

        UI._staticFrame = self.__frame

        self.loop = QTimer(self.__frame)
        self.loop.setInterval(1000)
        self.loop.timeout.connect(self.loopFunc)
        self.loop.start()

        self.inputOne: CustomLineEdit = self.__frame.input_LineEditOne
        self.inputTwo: CustomLineEdit = self.__frame.input_LineEditTwo
        self.consoleLog: CustomLabel = self.__frame.debugConsole_text
        self.launchButton: QSvgPlayButton = self.__frame.play_button
        self.genshinStatus: QWidget = self.__frame.status_conditionOne_box
        self.fpsurStatus: QWidget = self.__frame.status_conditionTwo_box
        self.mgtStatus: QWidget = self.__frame.status_conditionThree_box

    def exec(self) -> None:
        self.__app.exec()

    def loopFunc(self) -> None:
        pass

class CustomSvgWidget(QSvgWidget):
    def __init__(self, f: str, p: QWidget | None = None):
        super().__init__(f, p)
        self.renderer().setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)

class QSvgPlayButton(QSvgWidget):
    def __init__(self):
        super().__init__(os.path.join(assetsFolder, "play_button.svg"))
        self.renderer().setAspectRatioMode(Qt.AspectRatioMode.KeepAspectRatio)
    
class CustomInputWidget(QWidget):
    def __init__(self, size: QSize):
        super().__init__()
        self.setFixedSize(size)
        self.setObjectName("InputDirectory")
        
        self.lineEdit: QLineEdit = QLineEdit(self)
        self.lineEdit.setFixedSize(self.size())

class CustomLabel(QLabel):
    @property
    def editableText(self) -> str:
        return self.text()

    @editableText.setter
    def editableText(self, value: str) -> None:
        self.setText(value)

class CustomLineEdit(QLineEdit):
    def __init__(self, size: QSize, text: str = "", parent: QWidget | None = None):
        super().__init__(parent)
        self.setFocus()
        self.setFixedSize(size)
        self.setObjectName("InputDirectory")
        self.setTextMargins(5, 0, 0, 0)

        self.topLabel: QLabel = QLabel(text)
        self.topLabel.setObjectName("topLabel")
        self.topLabel.setContentsMargins(5, 0, 0, 0)
        self.opacityFx = QGraphicsOpacityEffect(self.topLabel)
        self.opacityFx.setOpacity(1.0)
        self.topLabel.setGraphicsEffect(self.opacityFx)
        self.topLabel_fadeAnim = QPropertyAnimation(self.opacityFx, b'opacity')

        #self.inputLabel: QLabel = QLabel()
        #self.inputLabel.setObjectName("inputLabel")
        #self.inputLabel.setContentsMargins(5, 0, 0, 0)
        #self.textChanged.connect(self.inputLabel.setText)

        self.containerLayout = QStackedLayout(self)
        self.containerLayout.setStackingMode(QStackedLayout.StackingMode.StackAll)
        self.containerLayout.addWidget(self.topLabel)
        #self.containerLayout.addWidget(self.inputLabel)

    def _hidePlaceholder(self, duration: int = 250) -> None:
        self.topLabel_fadeAnim.setEndValue(0.0)
        self.topLabel_fadeAnim.setDuration(duration)
        self.topLabel_fadeAnim.start()

    def _showPlaceholder(self, duration: int = 250) -> None:
        self.topLabel_fadeAnim.setEndValue(1.0)
        self.topLabel_fadeAnim.setDuration(duration)
        self.topLabel_fadeAnim.start()
    
    @property
    def editableText(self) -> str:
        return self.text()

    @editableText.setter
    def editableText(self, value: str) -> None:
        self._hidePlaceholder(0)
        self.setText(value)

    def focusInEvent(self, a0: QFocusEvent | None) -> None:
        if self.text() == "":
            self._hidePlaceholder()
        super().focusInEvent(a0)

    def focusOutEvent(self, a0: QFocusEvent | None) -> None:
        if self.text() == "":
            self._showPlaceholder()

        super().focusOutEvent(a0)
    
    def enterEvent(self, event: QEnterEvent | None) -> None:
        if not self.hasFocus() and self.text() == "":
            self._hidePlaceholder()

    def leaveEvent(self, event: QEvent | None) -> None:
        if not self.hasFocus() and self.text() == "":
            self._showPlaceholder()

class ControlMenu(QWidget):
    class DragWidget(QWidget):
        def __init__(self):
            super().__init__()

            self.setObjectName("DragWidget")
            self.layout: QHBoxLayout = QHBoxLayout(self)
            self.layout.setContentsMargins(globalMargin)

            self.img = CustomSvgWidget(os.path.join(assetsFolder, "drag_button.svg"))
            self.layout.addWidget(self.img)

        def showEvent(self, e: QShowEvent):
            self.accurateXY: QPoint = self.mapTo(self.window(), QPoint(0, 0))

        def mousePressEvent(self, e: QMouseEvent):
            self.mousePositionOnWidget: QPoint = e.pos()

        def mouseMoveEvent(self, e: QMouseEvent):
            dif = [
                e.globalPosition().toPoint().x() - (self.accurateXY.x() + self.mousePositionOnWidget.x()),
                e.globalPosition().toPoint().y() - (self.accurateXY.y()+ self.mousePositionOnWidget.y())
            ]
            self.window().move(dif[0], dif[1])

    class Button(QPushButton):
        def __init__(self, icoFile: str, func):
            super().__init__()

            self.clicked.connect(func)
            self.setIcon(QIcon(os.path.join(assetsFolder, icoFile)))
            self.setIconSize(QSize(int(self.sizeHint().width() * 0.75), int(self.sizeHint().height() * 0.75)))
            
    def __init__(self, parent: QWidget | None = None, ):
        super().__init__(parent)
        self.setObjectName("ControlMenu")
        self.setFixedSize(programControlBarSize)

        self.self_layout: QHBoxLayout = QHBoxLayout(self)
        self.self_layout.setContentsMargins(globalMargin)

        self.titleBar_container: QWidget = QWidget()
        self.titleBar_container.setObjectName("TitleBar")
        self.titleBar_container.setFixedSize(titleBarSize)

        self.titleBar_containerLayout: QVBoxLayout = QVBoxLayout(self.titleBar_container)
        self.titleBar_containerLayout.setContentsMargins(2, 0, 0, 0)

        self.titleBar_box: QWidget = QWidget()
        self.titleBar_box.setObjectName("box")
        self.titleBar_box.setFixedSize(int(self.titleBar_container.width() * 0.9), int(self.titleBar_container.height() * 0.8))

        self.titleBar_text: CustomLabel = CustomLabel(programTitle, self.titleBar_box)
        self.titleBar_text.setObjectName("text")
        self.titleBar_text.setContentsMargins(5, 0, 0, 0)

        self.titleBar_containerLayout.addWidget(self.titleBar_box, alignment=Qt.AlignmentFlag.AlignVCenter)
        
        self.control_buttons_container: QWidget = QWidget()
        self.control_buttons_container.setObjectName("ControlButtons")
        self.control_buttons_container.setFixedSize(controlpanelBarSize)
        
        self.control_buttons_containerLayout: QHBoxLayout = QHBoxLayout(self.control_buttons_container)
        self.control_buttons_containerLayout.setContentsMargins(controlpanel_buttonsPadding)
        self.control_buttons_containerLayout.setSpacing(controlpanel_buttonsSpacing)

        self.control_buttons_dragBox: ControlMenu.DragWidget = ControlMenu.DragWidget()
        self.control_buttons_dragBox.sizeHint = lambda: controlpanel_dragBoxSizeHint

        self.control_buttons_button1: ControlMenu.Button = ControlMenu.Button("minimize_button.svg", lambda: UI._staticFrame.setWindowState(Qt.WindowState.WindowMinimized))
        self.control_buttons_button1.sizeHint = lambda: controlpanel_buttonsSizeHint

        self.control_buttons_button2: ControlMenu.Button = ControlMenu.Button("exit_button.svg", UI._staticApp.quit)
        self.control_buttons_button2.sizeHint = lambda: controlpanel_buttonsSizeHint

        self.control_buttons_containerLayout.addStretch(1)
        self.control_buttons_containerLayout.addWidget(self.control_buttons_dragBox, alignment=Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight)
        self.control_buttons_containerLayout.addWidget(self.control_buttons_button1)
        self.control_buttons_containerLayout.addWidget(self.control_buttons_button2)
        
        self.self_layout.addWidget(self.titleBar_container, alignment=(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignLeft))
        self.self_layout.addWidget(self.control_buttons_container, alignment=(Qt.AlignmentFlag.AlignRight))

class QCustomMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(programTitle)
        self.setFixedSize(programSize)
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.__init_body()

    def __init_body(self) -> None:
        self.top_container: QWidget = QWidget()
        self.top_container.setObjectName("TopFrame")
        self.top_containerLayout: QVBoxLayout = QVBoxLayout(self.top_container)
        self.top_containerLayout.setContentsMargins(globalMargin)
        self.top_containerLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.main_control_frame: ControlMenu = ControlMenu()

        self.main_frame: QWidget = QWidget()
        self.main_frame.setObjectName("MainMenu")
        self.main_frame.setFixedSize(menuSize)
        self.main_frameLayout: QVBoxLayout = QVBoxLayout(self.main_frame)
        self.main_frameLayout.setContentsMargins(globalMargin)
        self.main_frameLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.top_containerLayout.addWidget(self.main_control_frame)
        self.top_containerLayout.addWidget(self.main_frame)

        self.input_LineEditOne: CustomLineEdit = CustomLineEdit(menu_inputSize, "3D Migoto")
        self.input_LineEditTwo: CustomLineEdit = CustomLineEdit(menu_inputSize, "FPS Unlocker")

        self.middleContainer: QWidget = QWidget()
        self.middleContainer.setObjectName("MiddleContainer")
        self.middleContainerLayout: QHBoxLayout = QHBoxLayout(self.middleContainer)
        self.middleContainerLayout.setContentsMargins(globalMargin)

        self.play_button: QSvgPlayButton = QSvgPlayButton()

        self.status_container: QWidget = QWidget()
        self.status_container.setObjectName("StatusContainer")
        self.status_container.setFixedSize(statusPanelSize)
        self.status_containerLayout: QGridLayout = QGridLayout(self.status_container)
        self.status_containerLayout.setHorizontalSpacing(5)
        self.status_containerLayout.setContentsMargins(globalMargin)
        self.status_containerLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.status_conditionOne_box: QWidget = QWidget()
        self.status_conditionOne_box.setObjectName("statusBox")
        self.status_conditionOne_box.setFixedSize(statusBoxSize)
        self.status_conditionOne_label: QLabel = QLabel("Genshin")

        self.status_conditionTwo_box: QWidget = QWidget()
        self.status_conditionTwo_box.setObjectName("statusBox")
        self.status_conditionTwo_box.setFixedSize(statusBoxSize)
        self.status_conditionTwo_label: QLabel = QLabel("FPS UR")
        
        self.status_conditionThree_box: QWidget = QWidget()
        self.status_conditionThree_box.setObjectName("statusBox")
        self.status_conditionThree_box.setFixedSize(statusBoxSize)
        self.status_conditionThree_label: QLabel = QLabel("Migoto")

        self.status_containerLayout.addWidget(self.status_conditionOne_box, 0, 0)
        self.status_containerLayout.addWidget(self.status_conditionOne_label, 0, 1)
        self.status_containerLayout.addWidget(self.status_conditionTwo_box, 1, 0)
        self.status_containerLayout.addWidget(self.status_conditionTwo_label, 1, 1)
        self.status_containerLayout.addWidget(self.status_conditionThree_box, 2, 0)
        self.status_containerLayout.addWidget(self.status_conditionThree_label, 2, 1)

        self.middleContainerLayout.addWidget(self.play_button)
        self.middleContainerLayout.addWidget(self.status_container)

        self.debugConsole_container: QWidget = QWidget()
        self.debugConsole_containerLayout: QVBoxLayout = QVBoxLayout(self.debugConsole_container)
        self.debugConsole_containerLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.debugConsole_containerLayout.setContentsMargins(0, 15, 0, 0)
        self.debugConsole_containerLayout.setSpacing(0)

        self.debugConsole_logLabel: QLabel = QLabel("debug console")
        self.debugConsole_logLabel.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self.debugConsole_log: QWidget = QWidget()
        self.debugConsole_log.setObjectName("debugLog")
        self.debugConsole_log.setFixedSize(debugConsoleSize)
        self.debugConsole_text: CustomLabel = CustomLabel("output newline one\noutput newline two", self.debugConsole_log)
        
        self.debugConsole_containerLayout.addWidget(self.debugConsole_logLabel)
        self.debugConsole_containerLayout.addWidget(self.debugConsole_log)

        self.main_frameLayout.addWidget(self.input_LineEditOne)
        self.main_frameLayout.addWidget(self.input_LineEditTwo)
        self.main_frameLayout.addWidget(self.middleContainer)
        self.main_frameLayout.addWidget(self.debugConsole_container)

        self.setCentralWidget(self.top_container)



"""
for debugging purposes
"""
if __name__=="__main__":
    UI().exec()