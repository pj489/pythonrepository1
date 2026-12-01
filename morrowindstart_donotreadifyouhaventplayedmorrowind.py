#the start of morrowind. slightly different, added details. was a work in progress



name = "argonian"
falsegods = ["Vivec", "Sotha Sil", "Almalexia"]
nerevs = ["Nerevar", "Nerevarine", "Indoril Nerevar", "Nerevar Indoril", "Indoril Nerevar Mora"]
contstring = " // continue? // y / n // -- "
contin = "n"
waitdia = 0

def trainacrobatics(lvl,location,exp,expreq):
    if expreq == 0:
        expreq = lvl * 2
        exp = 0
    keeptrain = "y"
    while keeptrain == "y":
        print("You jumped in place in ", location, ".")
        print("You gained acrobatics exp.")
        exp += 1
        expreq -= 1
        if expreq == 0:
            print("You leveled your acrobatics.")
            exp = 0
            keeptrain = input(contstring)
    else:
        print("You stopped training acrobatics.")
        


print("'Each event is preceded by Prophecy. \n But without the hero, \n there is no Event' \n-Zurin Arctus | the Underking")
print("In the waning years of the \n Third Era of Tamriel, \n a prisoner born on a certain day \n to uncertain parents was sent \n under guard, without explanation, to \n Morrowind, ignorant of the role he was \n to play in that nation’s history…")
print("loud, smooth, female voice: 'They have taken you from the Imperial City’s prison, first by carriage and now by boat, to the east to Morrowind. Fear not, for I am watchful, you have been chosen.'")
print("male, scratchy voice: 'Wake up, we are here. Why are you shaking? Are you okay? Wake up!'")
name = input("In front of you is Jiub. \n Jiub: 'Stand up... there you go. You were dreaming. What's your name?'")
name2 = name.lower()
name2 = name2.title()
match name2: 
    case "Jiub":
        print("Jiub: 'What? Really?'")     
    case "Dagoth Ur":
        print("Jiub: 'Are you joking? People are going to take that terribly.'")       
if name2 in falsegods:
    print("Jiub: 'Is that actually your name?'")
if name2 in nerevs:
    print("Jiub: 'Are you ill? You must have had a bad dream.'")
print("Jiub: 'Well, not even last night's storm could wake you. I heard them say we've reached Morrowind, I'm sure they'll let us go.'")
print("A guard starts walking up.")
print("Jiub: 'Quiet, here comes the guard.' \n Guard: 'This is where you get off, come with me.' \n Jiub: 'You'd better do as they say.'")
while contin == "n":
    contin = input(contstring)
    if contin == "y":
        print("You follow the guard, and arrive at the ship exit.\n Guard: 'Get yourself up on deck, and let’s keep this as civil as possible.'")
        break
    else:
        if waitdia == 0:
            print("The guard walks away before you do. He waits impatiently.")
        if waitdia == 1:
            print("The guard is waiting for you near the exit. he seems impatient.")
        waitdia = 1
        continue
    
    
