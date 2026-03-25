#Program for demonstrating data Encapsulation..
#Same example of Account3.py
#CurrentAccountEx1.py===>>File name and module name.
class Account:
    def __getaccdet(self): #This will hide complete method.
        self.acno=999
        self.cname="Rossum"
        self.bal=5.6
        self.pin=7867
        self.bname="SBI"

    def getAcInfo(self):
        self.__getaccdet()
        print("Account number=",ac.acno)
        print("Account Holder name=", ac.cname)
        print("Account balance=",ac.bal)
        print("Account pin=",ac.pin)
        print("Account branch name=", ac.bname)
#Main program...
ac=Account()
ac.getAcInfo()