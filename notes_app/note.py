class Note:
    def __init__(self, text: str, timestamp: float) -> None:
        self.text = text
        self.timestamp = timestamp

    def __repr__(self) -> str:
        class_name = type(self).__name__
        return f"{class_name}({self.text!r}, {self.timestamp!r})"
