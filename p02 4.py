class LabDoor:
    def __init__(self, name, log):
        self.name = name
        self.log = log
        self.is_open = False

    def __enter__(self):
        if self.is_open:
            raise RuntimeError("Дверь уже открыта")
        self.is_open = True
        self.log.append(f"open:{self.name}")
        return self

    def __exit__(self, exc_type, exc, tb):
        self.is_open = False
        self.log.append(f"close:{self.name}")
        return False