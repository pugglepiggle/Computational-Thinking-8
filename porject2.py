print ("you're at a petstore, what pet do you want?")
print ("dog, turtle or cat")
pet1 = input ("")
if pet1 == "dog":
    print ("what type of dog do you want?")
    print ("pug or bulldog?")
    print ("")
    dogtype = input ("")
    if dogtype == "pug":
        print ("")
        print("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("you get a puggle!")
        print ("")
        print("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    elif dogtype == "bulldog":
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print("you get a bulldog!")
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    else:
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("that's not an option, are you sure you spelt it right?")
        input ("")
        print ("try resarting the game.")
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")

elif pet1 == "turtle":
    print ("what type of turle do you want?")
    print ("snapping turtle or teenage mutant ninja turtle? or giant tortis")
    turtletype = input ("")
    if turtletype == "snapping turtle":
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("you get a snapping turtle!")
        input ("")
        print ("ow it bit you!!")
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    elif turtletype == "teenage mutant ninja turtle":
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("turtles in a half shell")
        input ("")
        print ("turtle power!")
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    elif turtletype == "giant tortis":
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("thats a big turttle")
        input ("")
        print ("coooollll!")
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    else: 
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("that's not an option, are you sure you spelt it right?")
        input ("")
        print ("try restarting the game.")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")

elif pet1 == "cat":
    print ("what type of cat do you want?")
    print ("tabby cat or garfeild")
    cattype = input ("")
    if cattype == "garfeild":
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("you get garfield")
        print ("... he's asking for lasanga")
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    elif cattype == "tabby":
        print ("you get a tabby!")
        print ("meow!")
    else: 
        print ("")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
        print ("that's not an option, are you sure you spelt it right?")
        input ("")
        print ("try restarting the game.")
        print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")

else:
    print ("")
    print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")
    print ("the pet store doesn't have that..")
    input ("")
    print ("try resarting the game.")
    print ("")
    print ("﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌")



