# simulator where all you do is train acrobatics in seyda neen. was probably a work in progress. removed the incomplete menu options
# work in progress menu: Actions: Train // Inventory // Journal // World // Fight // Save
contstring = " // continue? // y / n // -- "


level = 1
location = "Seyda Neen"
exp = 0
expreq = 2

normalskillrate = 2
minorskillrate = 1.80
majorskillrate = 1.50
acroskillrate = normalskillrate
strength = 40
strength_available = 0

def trainacrobatics(lvl,location,exp,expreq,skillstatus):
    keeptrain = "y"
    while keeptrain == "y":
        print("You jumped in place in ",location, ".")
        print("You gained acrobatics exp.")
        exp += 1
        if exp >= expreq:
            print("You leveled your acrobatics to",lvl)
            exp -= expreq
            lvl += 1
            expreq = lvl * 2
            keeptrain = input(contstring)
    else:
        print("You stopped training acrobatics.")
        return lvl
        

menuselect = input("Actions: Train")

match menuselect:
    case train:
        trainselect = input("Train: Acrobatics // Back")

if trainselect == "acrobatics":
    level_added_for_strength = trainacrobatics(level,location,exp,expreq,acroskillrate)
    strength_available += level_added_for_strength / 3
    if strength_available > 5:
        strength_available = 5
    print(strength_available, "attribute points")
    
