import json
import os

class CustomPrints:
    def __init__(self) -> None:
        pass
        
    def consolePrint(*msgs: object, startString: str = "", endString: str = "", commaModifier:str = " ") -> None:
        r""" 
            Customized print, used for the console interface and python's terminal

            startString appends before the output

            endString appends after the output
            
            commaModifier changes the way the set of msgs joined together:
                consolePrint("banana", "apple", commaModifier = "\n"); output: "banana\napple"
        """
        stringMsg = startString + commaModifier.join(map(str, msgs)) + endString
        print(stringMsg)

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