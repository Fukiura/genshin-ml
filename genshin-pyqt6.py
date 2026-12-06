import os
import subprocess
import json
import uifunctions
from ui import UI
from utils import CustomPrints
from utils import CustomJsonParser
from time import sleep

class Status:
    """
        The status for the program, remains primarily as a static class
    """
    mgt_inst: subprocess.Popen | None = None
    fpsUnlk_inst: subprocess.Popen | None = None
    genshin_inst: str | None = None
    runningProcessesList: list[str] | None = None
    is_running: bool = False
    changedFileLocation: bool = False

    @staticmethod
    def detect_process(proc: str) -> bool:
        appList = subprocess.Popen(["tasklist", "/fi", f"IMAGENAME eq {proc}"], stdout=subprocess.PIPE, text=True)
        for l in appList.stdout:
            if proc in l:
                return True
        return False
    
def Status_loop() -> None:
    if Status.detect_process("3DMigoto Loader.exe"):
        CustomInterface.toggleStatus(CustomInterface.mgtStatus, 1)
    else:
        CustomInterface.toggleStatus(CustomInterface.mgtStatus, 0)

    if Status.detect_process("fps.exe"):
        CustomInterface.toggleStatus(CustomInterface.fpsurStatus, 1)
    else:
        CustomInterface.toggleStatus(CustomInterface.fpsurStatus, 0)

    if Status.detect_process("GenshinImpact.exe"):
        CustomInterface.toggleStatus(CustomInterface.genshinStatus, 1)
    else:
        CustomInterface.toggleStatus(CustomInterface.genshinStatus, 0)

uifunctions.Status_loop = Status_loop

def runButton_handler(str1: str, str2: str) -> None:
    SavedFile.curMigotoDir = str1
    SavedFile.curFpsUrDir = str2

    if (
        not Status.is_running and
        os.path.exists(SavedFile.curMigotoDir) and SavedFile.curMigotoDir.endswith(".exe") and
        os.path.exists(SavedFile.curFpsUrDir) and SavedFile.curFpsUrDir.endswith(".exe")
    ):
        Status.is_running = True
        Status.mgt_inst = subprocess.Popen([SavedFile.curMigotoDir])
        Status.fpsUnlk_inst = subprocess.Popen([SavedFile.curFpsUrDir])

        CustomPrints.consolePrint("Running!")

    else:
        CustomPrints.consolePrint("Running failed.")

    SavedFile.write()
uifunctions.Status_runButton_handler = runButton_handler

def exit_handler() -> None:
    consolePrint("Closing")
    
    if Status.mgt_inst:
        if Status.mgt_inst.poll() is None:
            Status.mgt_inst.terminate()
        Status.mgt_inst = None

    if Status.fpsUnlk_inst:
        if Status.fpsUnlk_inst.poll() is None:
            Status.fpsUnlk_inst.terminate()
        Status.fpsUnlk_inst = None

    root.destroy()

def load_saved_inputs(interface: UI, save: CustomJsonParser) -> None:
    save.read()
    interface.inputOne.editableText = save.savedMigotoDir
    interface.inputTwo.editableText = save.savedFpsUrDir


CustomInterface: UI = UI()
SavedFile: CustomJsonParser = CustomJsonParser("settings.json")
load_saved_inputs(CustomInterface, SavedFile)

uifunctions.in1 = CustomInterface.inputOne
uifunctions.in2 = CustomInterface.inputTwo

uifunctions.debugConsole = CustomInterface.consoleLog
CustomPrints.consolePrint("Loading ...")
CustomPrints.consolePrint("Successfully loaded everything!")

CustomInterface.exec()