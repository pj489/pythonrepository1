# this code was made by hand in github itself and in the pycode app. note: this was done quickly to add to the portfolio.
# ideally, the full menu would be "cage('1'), food('2'), water('3'), or socialization('4')" but im worried the application slots will run out
# this doesn't account for user input type error in the volume calculation yet.
# the formula for budgie cage requirements (1 + (cagevuser - 7500) / 3500) is from baddog121 on reddit. 
# another source is https://www.budgiecare.org/budgie-cages.php for the materials. otherwise i have experience with budgies

def testcage():
    cageluser = float(input("How big is your cage's length? Type the number only. Use inches. Ex: 30 --   "))
    cagewuser = float(input("How big is your cage's height? Type the number only. Use inches. Ex: 18 --   "))
    cagehuser = float(input("How big is your cage's width? Type the number only. Use inches. Ex: 18 --   "))
    cagevuser = cageluser * cagewuser * cagehuser
    cagebudgieamount = 1 + (cagevuser - 7500) / 3500
    print("The volume is " + str(cagevuser) + " cubic inches. Your cage can house up to " + str(cagebudgieamount) + " budgie(s).\n")
    if cagebudgieamount < 1:
        print("This cannot fit a budgie in it. 30L * 18W * 18H is generally recommended for one budgie.\n")
    cagebarspaceuser = float(input("How many inches of bar space does the cage have? Type the number only. Use inches. Ex: 0.5 --   "))
    if cagebarspaceuser > 0.5:
        print("This bar space is unsafe for budgies as it is too wide. 0.5 inches is recommended.")
def testcagematerial():
    cagematerialuser = input("Answer '1' if your cage contains zinc, lead, or brass. \n Answer '0' or leave this answer blank if not.\n")
    if cagematerialuser == "1":
        print("Zinc, lead, and brass cages are toxic to budgies.\n")
    else:
        print("Stainless steel and other non toxic materials are good for budgie cages.")

def testfood():
    cagefooduser_s = input("Is the base of your bird food seed or pellets? \n Type '0' for seed and '1' for pellets.\n")
    match cagefooduser_s:
        case "1":
            print("You are giving your budgie the proper food base type. \n")
        case "0":
            print("It would be recommended to try switching them over to pellets. \n Though, be careful if transitioning, because they may starve themselves rather than eat a food base type they do not approve of.\n")
        case _: 
            print("Pellets are recommended.")
    cagefooduser_b = input("do you add fruits or vegetables to your budgie's diet? \n Type '0' for no and '1' for yes.\n")
    match cagefooduser_b:
        case "1":
            print("You are helping them with additives. \n Remember that they can only have certain fruits and vegetables in moderation.\n")
        case "2": 
            print("Certain fruit and vegetables, in a moderation that is healthy for the budgie, are recommended.\n")
        case _:
            print("Certain fruits and vegetables, in moderation, are recommended.")
        
def menu(cont):
    testscenario = input("Do you want to test your budgie's cage('1') or food('2')? \n Answer '0' to exit. Note: any unsupported input will result in an exit question automatically.\n")
    cont = 1
    while cont == 1:
        match testscenario:
            case "1": 
                testcage()
                testcagematerial()
                cont = 1
                return cont
            case "2":
                testfood()
                cont = 1
                return cont
            case "0": 
                cont = 0
                print("quitting\n")
                return cont
                break
            case _:
                if input("Do you want to quit? Type '1' for no and anything else or nothing for yes.") == "1":
                    cont = 1
                    return cont
                else:
                    cont = 0
                    return cont
                    break              
                    
contprogram = 1
while contprogram == 1:
    contprogram = menu(contprogram)
