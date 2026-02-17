#ATM.py===>File name and module name
#ATMMainProg.py====MAin program,,,,
from ATMExcept import DepositError,WithdrawError,InSuffFundError
from ATMMenu import Menu
import sys
from ATMOperations import deposit,withdraw,balenq
def project():
    while True:
        Menu()
        try:
            ch=int(input("Enter your choice: "))
            match(ch):
                case 1:
                    try:
                        deposit()
                    except ValueError:
                        print("\t Don't try to deposit alnums,strs and symbols--Invalid Deposit---try again")
                    except DepositError:
                        print("\t Don't try to deposit negative and zero values.try again")
                case 2:
                    try:
                        withdraw()
                    except ValueError:
                        print("\t Don't try to withdraw alnums,strs and symbols--Invalid Withdraw---try again")
                    except WithdrawError:
                        print("\t Don't try to withdraw negative and zero values.try again")
                    except InSuffFundError:
                        print("\t Your account xxxxxxxxxxx123 does not have sufficients fund..")
                    except:
                        print("\t Oops something went wrong!!!")
                case 3:
                    balenq()
                case 4:
                    print("Thnx for using this program")
                    break
                case _:
                    print("Your selection of operation is wrong----try again")
        except ValueError:
            print("Don't enter strs,alnums,symbols and floats as choice.")