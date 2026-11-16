import random

# Get user to input how many random numbers they want
random_numbers = int(input("Enter the number of Random numbers you want to generate: "))
# Generate this many random numbers
for i in range(1,random_numbers+1):
    print(f"Random integer {i}:", random.randint(0, 10000))
# Write the random numbers to a file named random.txt, one number per line
