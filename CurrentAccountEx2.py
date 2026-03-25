#Program for demonstrating data Encapsulation..
#CurrentAccountEx2.py===>>File name and module name.
class Account:
    def __init__(self):
        self.__acno=999
        self.cname="Rossum"
        self.__bal=5.6
        self.__pin=7867
        self.bname="SBI"

    def getAcInfo(self):
        print("Account number=",self.__acno) ##===In current class data will be accessed by __
        print("Account Holder name=", self.cname)
        print("Account balance=",self.__bal)
        print("Account pin=",self.__pin)
        print("Account branch name=", self.bname)
#Main program...
ac=Account()
ac.getAcInfo()