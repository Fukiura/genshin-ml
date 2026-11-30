from typing import TypeVar, Generic

T = TypeVar("T")
class Var(Generic[T]):
    varList: list[Var] = []

    def __init__(self, name: str, val: T):
        self._name: str = name
        self._val: T = val

        Var.varList.append(self)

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

class StyleSheet:
    @staticmethod
    def replaceVars(QCSSstylesheet: str) -> str:
        for var in Var.varList:
            QCSSstylesheet = QCSSstylesheet.replace(var.name, var.value)
        return QCSSstylesheet

if __name__=="__main__":
    x = Var("x", "banana")
    y = Var("y", 123)
    print(x)