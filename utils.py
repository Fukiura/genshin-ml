import json
import os
from typing import TypeVar, Generic

class CustomPrints:
    def __init__(self) -> None:
        pass
        
    def consolePrint(*msgs: object, startString: str = "",endString: str = "", commaModifier:str = " ") -> None:
        r""" 
            Customized print, used for the console interface and python's terminal

            startString appends before the output

            endString appends after the output
            
            commaModifier changes the way the set of msgs joined together:
                consolePrint("banana", "apple", commaModifier = "\n"); output: "banana\napple"
        """
        stringMsg = startString + commaModifier.join(map(str, msgs)) + endString
        # print(stringMsg)

T = TypeVar("T")
class CustomCSSParser:
    class Var(Generic[T]):
        varList: list[CustomCSSParser.Var] = []

        def __init__(self, name: str, val: T):
            self._name: str = name
            self._val: T = val

            CustomCSSParser.Var.varList.append(self)

        def __call__(self, *args, **kwds):
            return super().__call__(*args, **kwds)

        @property
        def name(self) -> str:
            return self._name

        @name.setter
        def name(self, val) -> None:
            self._name = val

        @property
        def value(self) -> T:
            return self._val

        @value.setter
        def value(self, val: T) -> None:
            self._val = val

    @staticmethod
    def replaceVars(QCSSstylesheet: str) -> str:
        for var in CustomCSSParser.Var.varList:
            QCSSstylesheet = QCSSstylesheet.replace(var.name, var.value)
        return QCSSstylesheet

class CustomJsonParser:
    def __init__(self, fileName: str) -> None:
        self._fileName: str = fileName
        self._read: dict | None = None
        self.savedMigotoDir: str | None = None
        self.savedFpsUrDir: str | None = None
        self.curMigotoDir: str | None = None
        self.curFpsUrDir: str | None = None

    def _duplicate_write(self, toWrite: dict) -> bool:
        if os.path.exists(os.path.join(os.getcwd(), self._fileName)):
            with open(self._fileName, "r") as f:
                if toWrite == json.load(f):
                    print("Duplicate Write")
                    return True
        return False
    
    def read(self) -> None:
        if os.path.exists(os.path.join(os.getcwd(), self._fileName)):
            with open(self._fileName, "r") as f:
                read: dict = json.loads(f.read())
                self.savedMigotoDir = read.get("3DMigoto File Location")
                self.savedFpsUrDir = read.get("Fps Unlocker File Location")
            

    def write(self, mode: str = "") -> None:
        """
            Writes the inputted file locations from self.curMigotoDir and self.curFpsUrDir
            It doesn't write if either objects aren't changed(their text content)
        """
        format: dict = {
            "3DMigoto File Location": rf"{self.curMigotoDir}",
            "Fps Unlocker File Location": rf"{self.curFpsUrDir}"
        }

        match(mode):
            case "a":
                pass
            case _:
                if not self._duplicate_write(format):
                    with open(self._fileName, "w") as f:
                        json.dump(format, f, indent=4)