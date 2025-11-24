# Number-Sequence-
Description

A small, authentic Python script written  to explore how digits appear in numbers from 1 to N.
The program tries to:
    - Loop through all numbers from 1 to a user-defined limit
    - Analyze each number digit-by-digit
    - Store information in a dictionary
    - Let the user search for numbers containing a specific digit  
Features 

    -     Takes an upper limit N
    -     Prints all single-digit numbers (1-9)
    -    Attempts to extract and track digits in multi-digit numbers
    -    Uses a dictionary to map numbers ? list of digit-related data
    -    Asks user for a digit/place to search
    -    Tries to show which numbers contain the chosen digit

Code Details

    - Asks the user to type a number (e.g., 100) and stores it as integer in variable a.
    - This is the upper limit (we will work from 1 to a).
    - Creates a variable count and sets it to 9.
    - Intention unclear - probably meant to count something, but starting at 9 is strange.
    - Creates an empty dictionary d that will later try to store data about numbers.
    - Loops through every number i from 1 to a (inclusive).
    - b ? the number i converted to string (e.g., 25 ? "25")
    - l ? length of that string (how many digits)
    - If the number has 2 or more digits:
    - Creates an empty list called list
    - Loops through each position in the number (e.g., for 25 ? j=0 and j=1)
    - Checks if count < a (almost always true)
    - Increases count by 1 each time
    - Prints the actual digit b[j] and the current count value
    - Appends the count value (not the digit!) to the list
    - For single-digit numbers (1-9): just prints them directly
    - Asks user for a digit/number to search
    - If user enters a number > 9:
    - Loops through dictionary items
    - Checks if ch is in the list j
    - If user enters 0-9 ? just prints the digit itself
