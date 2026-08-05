def main():
    Ans = 0
    try :
        print("Enter First Number :")
        No1 = int(input())

        print("Enter Second Number")
        No2 = int(input())

        Ans = No1 / No2

        print("Division is successful")
    
    except ZeroDivisionError as zobj :                                      #specific eception block
        print("Exception occured due to second operand is 0 :", zobj)

    except ValueError as vobj :
        print ("Exception occured due to invalid datatype :",vobj)

    except Exception as eobj :                                              #generic except block
        print("Exception Occured",eobj)

    finally :
        print ("Inside finally block")


    print("Result is :" , Ans)

if __name__ == "__main__":
    main()