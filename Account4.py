#Program for demonstrating data Encapsulation..
#Account4.py===>>File name and module name.
class Account:
    def ______init__(self): # Here it is not possible to hide the constructor . It will became a method now after __
        self.acno=999
        self.cname="Rossum"
        self.bal=5.6
        self.pin=7867
        self.bname="SBI"
#NOTE==>>>. Once Any kind of method starts with __x43__()---It is called magic method or Dunder method