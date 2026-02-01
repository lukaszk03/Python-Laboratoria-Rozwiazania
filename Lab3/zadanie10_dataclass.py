# zadanie10_dataclass.py
from dataclasses import dataclass

@dataclass
class PunktData:
    x: int
    y: int

if __name__ == "__main__":
    p1 = PunktData(10, 20)
    p2 = PunktData(10, 20)
    
    print(p1) 
    print(f"Czy punkty są równe? {p1 == p2}")