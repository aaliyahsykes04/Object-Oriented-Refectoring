import math
import datetime
from abc import ABC, abstractmethod

#Domain Layer
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self._radius <= 0

    def calculate_area(self):
        return math.pi * (self._radius ** 2)
    
class Square(Shape):
    def __init(self,side):
        if side <=0:
            raise ValueError("Side must be postive")
        self.__side = side

    def calculate_area(self):
        return self.__side* self.__side
    

#Infrastructure Layer
class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass

class FileLogger(Logger):
    def __init_(self,filename):
        self.filename = filename

    def log (self, message):
        with open(self.filename, "a") as f:
            f.write(f"{message}\n")

#Service Layer
class ShapeService:
    def __init__ (self, logger: Logger):
        self.logger = logger 
        self.history = []

    def process_shape(self,shape: Shape):
        area= shape.calculate_area()
        timestamp = datetime.datetime.now().strfttime("%Y-#m-%d %H:%M")
        report = f"[{timestamp}] {shape.__class__.__name__} Area: {area:2f}"

        self.history.append(report)
        self.logger.log(report)
        print(f"Service Processed: {report}")

if __name__ == "__main__":
    logger = FileLogger("log.txt")
    service = ShapeService(logger)

    try:
        c = Circle(5)
        s = Square(10)

        service.process_shape(c)
        service.process_shape(s)
    except ValueError as e:
        print(f"Error: {e}")