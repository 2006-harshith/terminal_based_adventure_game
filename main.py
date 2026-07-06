import puzzle   #imports puzzle
import random   #imports random

print("Welcome to terminal adventure game")
print('''You have been locked in a very dangerous hotel. 
      There are 13 doors in the building. Each room has a very intricate puzzle that you need to solve with your skill and obtain keys.
      The exit door needs only 8 keys to escape. There are lots of hidden items. Each item has unique abilities which can help you escape   ''')


keys=0  #starting you will be given 0 keys.
l=[1,2,3,4,5,6,7,8,9,10,11,12]

while True:

    print('''
            1.Press 1 to enter a room
            2.Press 2 to try and escape the door
            3.Press 3 to see/save progress
            ''')
    
    print(f"the number of keys you have:{keys}")
    command=input()
    if command=='1':
        k=random.choice(l)
        l.remove(k)

        if len(l)>3:
            keys=puzzle.puzzle(keys,k) #main game calling from puzzle.py
        else:
            print("you have run out of room. try to escape. if you can. Otherwise you are stuck in a room forever..... ")


    elif command=='2':
        if keys>=7:
            print("Congrats!You have successfully escaped the building. ")
            break        
        else:
            print("You have not earned enough keys")
            continue
    elif command=='3':
        print("""enter 1 to save progress
                enter 2 to view progress""")
        progress=input()
        if progress=='1':
            save_file=open("prog.txt","w")
            length_l=len(l)
            t=f"keys:{keys} and rooms left:{length_l}"
            save_file.write(t)
            save_file.close()
        elif progress=='2':
            read_save_file=open("prog.txt","r")
            saving=read_save_file.read()
            print(saving)
            read_save_file.close()