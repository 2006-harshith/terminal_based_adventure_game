def puzzle(keys,room):
    import random
    
    if room==1:
        print("Welcome to the Sequence Identification Game!")    
        my_dict1={
        "(2,4,6,8,_)":10,
        "(3,6,12,24,48,_)":96,
        "(3,7,15,31,63,_)":127,
        "(5,6,9,14,21,_)":30,
        "(1,4,9,16,25,36,_)":49}
        random_sequence=random.choice(list(my_dict1.keys()))
        random_puzzle_answer=my_dict1[random_sequence]
        print(f"Find the next number for the sequence {random_sequence}")
        user_answer=int(input("enter your answer:"))
        if user_answer==random_puzzle_answer:
            print("Your answer is correct")
            keys+=1
        else:
            print("your answer is wrong")
        return keys
    elif room==2:
        print("Welcome to the Missing Letters Game!")
    
        # Dictionary containing words with some missing letters as values
        words = {
            "elephant": "e__p_ant",
            "giraffe": "gira__e",
            "hippopotamus": "hi__opot_mus",
            "kangaroo": "ka_g__oo",
            "zebra": "ze__a"
        }
        
        # Randomly select a word from the dictionary
        random_word = random.choice(list(words.keys()))
        puzzle = words[random_word]
        
        print(f"Find the missing letters in the word: {puzzle}")
        
        # Prompt the user to input the missing letters
        user_answer = input("Enter the missing letters: ").strip()
        
        # Check if the user's answer is correct
        correct_answer = ''.join([random_word[i] for i in range(len(random_word)) if puzzle[i] == '_'])
        
        if user_answer == correct_answer:
            print("Your answer is correct!")
            keys+=1
            
        else:
            print("Your answer is wrong. The correct answer was:", correct_answer)
        return keys
    elif room==3:
        print("Welcome to the Quiz Game! get atleast 2 correct to earn a key")
        score = 0

        questions = [
            {"question": "What is the capital of France?", "choices": ["A) London", "B) Paris", "C) Berlin"], "answer": "B"},
            {"question": "What does CPU stand for?", "choices": ["A) Central Processing Unit", "B) Control Processing Unit", "C) Central Program Unit"], "answer": "A"},
            {"question": "Which planet is known as the Red Planet?", "choices": ["A) Earth", "B) Mars", "C) Jupiter"], "answer": "B"}
          ]

        for q in questions:
            print("\n" + q["question"])
            for choice in q["choices"]:
                print(choice)
            answer = input("Enter your answer: ").upper()

            if answer == q["answer"]:
                score += 1
                print("Correct!")
            else:
                print(f"Wrong! The correct answer is: {q['answer']}")

        if score==2 or score==3:
            keys+=1
            print("you have earned a key!")
            
        else:
            print("puzzle lost")
        return keys
    elif room==4:   #check the game
        import numpy as np
        maze = np.array([['S', ' ', 'M', ' '],
                     [' ', ' ', ' ', 'E'],
                     ['M', ' ', ' ', ' '],
                     [' ', ' ', 'M', ' ']])
        position = (0, 0)  # Start position
        moves = {
            'up': (-1, 0),
            'down': (1, 0),
            'left': (0, -1),
            'right': (0, 1)
        }
        move_count = 0
        max_moves = 20  # Set a maximum number of moves before the game ends
        
        print("Navigate the maze by entering your moves (up, down, left, right). 'S' is the start, 'E' is the exit.")
        print("Congrats! you have opened a mega room. winning in this room awards you with 3 keys. best of luck, and dont miss out of the award")
        
        while position != (1, 3):  # Exit position
            print(f"Current position: {position}")
            move = input("Enter your move: ").strip().lower()

            
            if move not in moves:
                print("Invalid move. Try again.")
                continue
            
            # Calculate new position
            new_position = (position[0] + moves[move][0], position[1] + moves[move][1])
            
            # Check if new position is within bounds
            if 0 <= new_position[0] < maze.shape[0] and 0 <= new_position[1] < maze.shape[1]:
                if maze[new_position] != 'M':  # Check if not a mirror
                    position = new_position
                    move_count += 1
                    
                    # Provide hints
                    if move_count % 5 == 0:
                        if position == (1, 3):
                            print("You're at the exit!")
                        else:
                            print("Hint: The exit is in the lower right part of the maze.")
                else:
                    print("You hit a mirror! You cannot move there.")
            else:
                print("Out of bounds! Try a different direction.")
            
            # Check move count for max limit
            if move_count >= max_moves:
                print("You've made too many moves and the maze collapses around you. Game over!")
                break
        else:
            keys+=3
        print(f"Congratulations! You have escaped the maze in {move_count} moves!")
        return keys
    elif room==5:   #confirm game

        print("""A number guessing game where the player has limited attempts to guess the correct number.""")
        
        # Range for the random number
        lower_bound = 1
        upper_bound = 20
        # Maximum number of attempts
        max_attempts =5

        # The computer randomly selects a number between lower_bound and upper_bound
        number_to_guess = random.randint(lower_bound, upper_bound)
        
        print(f"Welcome to the Number Guessing Game!")
        print(f"Guess the number between {lower_bound} and {upper_bound}. You have {max_attempts} attempts.")

        attempts_left = max_attempts

        while attempts_left > 0:
            # Player input
            try:
                guess = int(input(f"Enter your guess ({attempts_left} attempts left): "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            
            # Check the guess
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number {number_to_guess} correctly!")
                break
            
            attempts_left -= 1
        
        if attempts_left == 0:
            print(f"Sorry, you've used all {max_attempts} attempts. The correct number was {number_to_guess}. Better luck next time!")
        else:
            keys+=1
        return keys
    elif room==6: 
        word_list = ["apple", "banana", "grape", "orange", "mango", "pineapple", "cherry", "strawberry", "kiwi"]
        def jumble_word(word):
            scrambled = list(word)
            random.shuffle(scrambled)
            return ''.join(scrambled)
        word = random.choice(word_list)
        scrambled_word = jumble_word(word)
        
        print("Welcome to the Jumbled Word Puzzle!")
        print(f"Here is your scrambled word: {scrambled_word}")
        
        attempts = 3 
        while attempts > 0:
            guess = input("Rearrange the letters to form a meaningful word: ").strip().lower()
            
            if guess == word:
                print("Congratulations! You guessed the correct word!")
                keys+=1
                break
            else:
                attempts -= 1
                if attempts > 0:
                    print(f"Wrong guess. Try again! You have {attempts} attempts left.")
                else:
                    print("Sorry, you've used all your attempts.")
                    print(f"The correct word was: {word}")
        return keys
    elif room==7:

        attempts=0
        while(attempts<1):
            import random
            print("Welcome to Rock, Paper, Scissors!")
            moves = ["rock", "paper", "scissors"]
            user_choice = input("Enter your choice (rock, paper, or scissors): ").lower()
            if user_choice not in moves:
                print("Invalid choice. Please choose rock, paper, or scissors.")
                return
            
            computer_choice = random.choice(moves)
            print(f"Computer chose: {computer_choice}")

            
            if user_choice == computer_choice:
                print("It's a tie!")
            elif (user_choice == "rock" and computer_choice == "scissors") or \
                (user_choice == "paper" and computer_choice == "rock") or \
                (user_choice == "scissors" and computer_choice == "paper"):
                print("You win!")
                attempts+=1
                keys+=1
            else:
                print("You lose!")
                attempts+=1
        return keys
    elif room==8:
        import time
        import random
        print("Welcome to the Speed Typing Test!")
        
        sentences = [
        "The storm passed quickly,leaving behind a clear,starry night.",
        "Python is a great programming language.",
        "Speed typing tests are a fun way to improve your typing skills.",
        "Sometimes,all it takes is a kind word to brighten someone's day.",
        "A strong work ethic and persistence are key to achieving long-term success."
        ]
        random_sentence=random.choice(sentences)
        print(f"Your sentence to type is:\n{random_sentence}")
        
        input("Press Enter when you're ready to start typing...")
        
        start_time = time.time()  # Start the timer
        
        player_input = input("Start typing: ")
        
        end_time = time.time() #end the timer
        
        time_taken = round(end_time - start_time, 2)
        if player_input == random_sentence:
            print(f"Well done! You typed the sentence correctly in {time_taken} seconds.")
            keys+=1
        else:
            print(f"Oops! You made a mistake. You took {time_taken} seconds.")
            print(f"The correct sentence was: {random_sentence}")
        return keys
    elif room==9:
        import time
        import random
        print("Welcome to the Stopwatch Game!")
        target_time = random.randint(3, 10)  # Target time between 3 and 10 seconds
        print(f"Try to stop the timer as close to {target_time} seconds as possible.")
        
        input("Press Enter to start the timer...")
        start_time = time.time()  # Record start time
        
        input(f"Press Enter again to stop the timer after {target_time} seconds...")
        stop_time = time.time()  # Record stop time
        
        elapsed_time = round(stop_time - start_time, 2)
        print(f"You stopped the timer at {elapsed_time} seconds.")
        
        if abs(elapsed_time - target_time) <= 0.5:
            print("Great job! You were very close to the target time.")
            keys+=1
        else:
            print("Better luck next time!")
        return keys
    elif room==10:
        import random
        trivia_questions = [
            ("The Earth is flat.", False),
            ("Python is a programming language.", True),
            ("The sun rises in the west.", False),
            ("Water boils at 100 degrees Celsius at sea level.", True),
            ("The capital of France is Berlin.", False),
            ("Humans have 5 senses.", True),
            ("Mount Everest is the tallest mountain in the world.", True),
            ("The human body has 206 bones.", True),
        ]

        
        statement, correct_answer = random.choice(trivia_questions)
            
        print("Welcome to the True or False Trivia Game!")
        print(f"\nQuestion: {statement}")
            
            
        answer = input("Is this statement True or False? (T/F): ").strip().lower()
            
            
        if answer == 't' and correct_answer:
            print("Correct! This statement is True.")
            keys+=1
        elif answer == 'f' and not correct_answer:
            print("Correct! This statement is False.")
            keys+=1
        else:
            print(f"Wrong! The correct answer is {'True' if correct_answer else 'False'}.")
        return keys
    elif room==11:
        import matplotlib.pyplot as plt
        import numpy as np
        
        def generate_quiz_plot(num_points):
            
            x = np.random.rand(num_points)
            y = np.random.rand(num_points)
            
            plt.scatter(x, y, color='blue')
            plt.title("Count the Number of Points in the Plot")
            plt.xlabel("X-axis")
            plt.ylabel("Y-axis")
            
            
            plt.show()

            return num_points  
        #def ask_question(correct_answer):

        num_points = np.random.randint(5, 21)  
        correct_answer = generate_quiz_plot(num_points)
        
        user_answer = int(input("How many points are in the plot? "))
        if user_answer == correct_answer:
            print("Correct! You guessed the right number of points.")
            keys+=1
            
                
        else:
            print(f"Wrong! The correct number of points was {correct_answer}.")
        return keys


        #ask_question(correct_answer,keys)
        ##if
            #keys+=1
    elif room==12:
        import numpy as np
        def display_views(top_view, side_view, front_view):
        
            print("\nTop View:")
            for row in top_view:
                print(' __  '* row.sum())
                print('|__| ' * row.sum())  
            print("\nSide View:")
            for num in side_view:
                print(' __  '* num)
                print('|__| ' * num)  
            
            print("\nFront View:")
            for num in front_view:
                print(' __  '* num)
                print('|__| ' * num)  

        def calculate_total_cubes(top_view):
            
            return np.count_nonzero(top_view)


        top_view = np.array([
            [1, 1, 0],
            [1, 1, 1],
            [0, 1, 1]
        ])

        side_view = [3, 2, 2]  
        front_view = [2, 3, 2]  


        display_views(top_view, side_view, front_view)


        guess = int(input("\nEnter your guess for the total number of cubes: "))
        actual_cubes = calculate_total_cubes(top_view)


        if guess == actual_cubes:
            print("Correct! You guessed the right number of cubes.")
            keys+=1
        else:
            print(f"Wrong! The correct number of cubes is {actual_cubes}.")
        return keys