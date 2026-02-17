#ATMOperations.py===>>>File name and module name..
from ATMExcept import DepositError,WithdrawError,InSuffFundError
bal=500.00 #Global variable ...comman for all three function
def deposit():
    damt=float(input("Enter your deposit amount:")) #Implicitly raises ValueError in the case of alnums,strs and special symbols.
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("Your Account xxxxxxxxxx123 Credited with INR:{}".format(damt))
        print("Ur Current balance in xxxxxxxxx123 INR:{}".format(bal))
def withdraw():
    global bal
    wamt=float(input("Enter your withdraw amount:")) ##Implicitly raises ValueError in the case of alnums,strs and special symbols.
    if(wamt<=0):
        raise WithdrawError
    elif((wamt+500)>bal):
        raise InSuffFundError
    else:
        bal=bal-wamt
        print("Your Account xxxxxxxxxx123 Debited with INR:{}".format(wamt))
        print("Ur Current balance in xxxxxxxxx123 INR:{}".format(bal))
def balenq():
    print("Ur Current balance in xxxxxxxxx123 INR:{}".format(bal))