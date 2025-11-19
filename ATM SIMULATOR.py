


class ATM():
    def __init__(self,n,p,b=0):
        self.name=n
        self.pin=p
        self.balance=b

    def check_balance(self,entered_pin):

        if self.pin==entered_pin:
            print("your balance is:",self.balance)
        else:
            print("pin is incorrect")
    def deposit(self,x,entered_pin):
        if self.pin==entered_pin:
            self.balance=self.balance+x
        else:
            print("failed")
    def withdraw(self,y,entered_pin):
        if self.pin==entered_pin:
            self.balance=self.balance-y
        else:
            print("pin is incorrect")
    def change_pin(self,old_pin,new_pin):
        if old_pin==self.pin:
            if new_pin==self.pin:
                print("pin is old pin enter a new pin")
            else:
                self.pin=new_pin
        else:
            print("pin is incorrect")



h1=ATM("arun",1234)
h1.check_balance(1234)
h1.deposit(5000,1234)
h1.withdraw(2000,1234)
h1.check_balance(1234)
h1.change_pin(1234,2156)
h1.check_balance(2156)



