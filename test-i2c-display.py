from RPLCD.i2c import CharLCD

# Initialize the LCD object
lcd = CharLCD(
    i2c_expander='PCF8574',
    address=0x27,
    port=1,
    cols=20,
    rows=4,
    dotsize=8,
    auto_linebreaks=True
)

# Clear display initially
lcd.clear()

try:
    import random
    import time
    
    # Random facts database
    facts = [
        "Did you know? Honey never spoils! Archaeologists have found edible honey in ancient Egyptian tombs.",
        "A group of flamingos is called a 'flamboyance' - how fitting!",
        "Bananas are berries, but strawberries aren't!",
        "The human brain contains approximately 86 billion neurons.",
        "Octopuses have three hearts and blue blood!",
        "A single cloud can weigh more than a million pounds.",
        "The shortest war in history lasted only 38-45 minutes!",
        "There are more possible games of chess than atoms in the observable universe.",
        "A jiffy is an actual unit of time: 1/100th of a second.",
        "The Great Wall of China isn't visible from space with the naked eye.",
        "Wombat poop is cube-shaped! Nature's little dice.",
        "The human nose can detect over 1 trillion different scents.",
        "A group of owls is called a 'parliament'.",
        "The word 'set' has the most definitions in the English language.",
        "Sharks have been around longer than trees!",
        "A single lightning bolt can power a 100-watt bulb for 3 months.",
        "The human body produces 25 million new cells every second.",
        "A group of crows is called a 'murder'.",
        "The first computer bug was an actual bug - a moth trapped in a computer.",
        "Dolphins have names for each other!",
        "The human heart beats about 100,000 times per day.",
        "A group of jellyfish is called a 'smack'.",
        "The shortest complete sentence in English is 'I am.'",
        "Penguins can jump as high as 6 feet in the air!",
        "The human brain uses about 20% of the body's total energy."
    ]
    
    print("LCD Display Ready!")
    print("Choose mode:")
    print("1. Interactive mode - type your own messages")
    print("2. Random facts mode - cycles through interesting facts")
    print("3. Quit")
    
    while True:
        choice = input("Enter choice (1, 2, or 3): ").strip()
        
        if choice == '1':
            # Interactive mode
            print("\n=== INTERACTIVE MODE ===")
            print("Type messages to display on the LCD (press Enter to display, 'back' to return to menu):")
            
            while True:
                user_input = input("Enter text to display: ")
                
                if user_input.lower() == 'back':
                    break
                
                # Clear screen and write new message
                lcd.clear()
                lcd.write_string(user_input)
                print(f"Displayed: {user_input}")
            
            print("Returning to main menu...")
            
        elif choice == '2':
            # Random facts mode
            print("\n=== RANDOM FACTS MODE ===")
            print("Cycling through random facts...")
            print("Press Ctrl+C to stop and return to menu")
            
            try:
                while True:
                    # Select a random fact
                    fact = random.choice(facts)
                    print(f"Displaying: {fact[:50]}...")
                    
                    # Clear screen and write the fact
                    lcd.clear()
                    lcd.write_string(fact)
                    
                    # Wait before showing next fact
                    time.sleep(8)  # 8 seconds per fact
                    
            except KeyboardInterrupt:
                print("\nFacts mode stopped. Returning to main menu...")
                lcd.clear()
                lcd.write_string("Facts mode stopped")
                time.sleep(2)
                
        elif choice == '3':
            break
            
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
    
    # Final message
    lcd.clear()
    lcd.write_string("Goodbye!")
    print("Display session ended.")

except Exception as e:
    print(f"Error: {e}")
    lcd.clear()
    lcd.write_string("Error occurred")
