
from database import get_db_connection

def add_questions():
    connection = get_db_connection()
    cursor = connection.cursor()

    questions = [
        # VARIABLES - MCQs
        ("Variables", "MCQ", "Which symbol is used for assignment in Python?",
         "==", "=", "!=", ":=", "B",
         None, "Easy", "Assignment operator", "Confusing assignment with comparison"),

        ("Variables", "MCQ", "Which is a valid Python variable name?",
         "2name", "student_name", "class", "student-name", "B",
         None, "Easy", "Variable naming", "Invalid variable naming"),

        ("Variables", "MCQ", "What is the output of x = 10; x = 20; print(x)?",
         "10", "20", "30", "Error", "B",
         None, "Easy", "Variable reassignment", "Thinking reassignment adds values"),

        ("Variables", "MCQ", "Which keyword is used to declare a variable in Python?",
         "var", "let", "No declaration keyword", "int", "C",
         None, "Easy", "Variable declaration", "Assuming explicit declaration is required"),

        ("Variables", "MCQ", "What is the output of x = 5; y = x; x = 8; print(y)?",
         "5", "8", "13", "Error", "A",
         None, "Medium", "Variable assignment", "Thinking y changes when x changes"),

        ("Variables", "MCQ", "Which statement assigns the same value to two variables?",
         "x = y = 10", "x == y == 10", "x, y == 10", "x = 10 == y", "A",
         None, "Medium", "Multiple assignment", "Confusing chained assignment with comparison"),

        ("Variables", "MCQ", "What is the data type of x in x = 12?",
         "str", "float", "int", "bool", "C",
         None, "Easy", "Variable data type", "Confusing integer and string"),

        ("Variables", "MCQ", "What happens when a variable is assigned a new value?",
         "Old value is always added", "Variable stores the new value",
         "Python creates an error", "Variable becomes constant", "B",
         None, "Easy", "Variable reassignment", "Thinking variables cannot be reassigned"),

        ("Variables", "MCQ", "Which function displays the value of a variable?",
         "input()", "type()", "print()", "len()", "C",
         None, "Easy", "Variable output", "Confusing input and output"),

        ("Variables", "MCQ", "What is the output of a = 4; b = 6; print(a + b)?",
         "46", "10", "2", "Error", "B",
         None, "Easy", "Variable arithmetic", "Confusing numeric addition with string concatenation"),

        # VARIABLES - DESCRIPTIVE
        ("Variables", "Descriptive", "What is a variable in Python? Give an example.",
         "", "", "", "", "",
         "A variable is a name used to refer to a value. Example: age = 20.",
         "Easy", "Variable basics", "Unable to explain variable storage"),

        ("Variables", "Descriptive", "Explain variable reassignment with an example.",
         "", "", "", "", "",
         "Reassignment means giving a variable a new value. Example: x = 5 followed by x = 10.",
         "Easy", "Variable reassignment", "Thinking reassignment adds to the old value"),

        ("Variables", "Descriptive", "Explain the rules for naming variables in Python.",
         "", "", "", "", "",
         "Names can contain letters, digits and underscores, cannot start with a digit, and cannot be Python keywords.",
         "Medium", "Variable naming", "Not recognising naming restrictions"),

        ("Variables", "Descriptive", "What is the difference between = and == in Python?",
        "", "", "", "", "",
         "= assigns a value, while == compares two values.",
         "Medium", "Assignment and comparison", "Confusing assignment with equality comparison"),

        ("Variables", "Descriptive", "Explain multiple assignment in Python with an example.",
         "", "", "", "", "",
         "Multiple assignment assigns values to multiple variables in one statement. Example: a, b = 10, 20.",
         "Medium", "Multiple assignment", "Unable to understand multiple assignment"),
                 # DATA TYPES - 10 MCQs

        ("Data Types", "MCQ", "Which data type is used to store whole numbers?",
         "int", "float", "str", "bool", "A", "", "Easy",
         "Integer", "Confusing integers with decimal numbers"),

        ("Data Types", "MCQ", "Which data type represents decimal numbers?",
         "int", "float", "str", "list", "B", "", "Easy",
         "Float", "Confusing integers and floats"),

        ("Data Types", "MCQ", "What is the data type of 'Hello'?",
         "int", "float", "str", "bool", "C", "", "Easy",
         "String", "Confusing strings with variables"),

        ("Data Types", "MCQ", "Which value represents Boolean False?",
         "0", "False", "'False'", "None", "B", "", "Easy",
         "Boolean", "Confusing Boolean and string values"),

        ("Data Types", "MCQ", "What is the output of type(10)?",
         "str", "float", "int", "bool", "C", "", "Easy",
         "Type Identification", "Incorrect type identification"),

        ("Data Types", "MCQ", "Which function converts a value into an integer?",
         "str()", "int()", "float()", "bool()", "B", "", "Easy",
         "Type Conversion", "Confusing type conversion functions"),

        ("Data Types", "MCQ", "What is the data type of 3.14?",
         "int", "float", "str", "bool", "B", "", "Easy",
         "Float", "Confusing decimal and integer values"),

        ("Data Types", "MCQ", "Which of these is a valid list?",
         "(1, 2, 3)", "[1, 2, 3]", "{1: 2}", "'1, 2, 3'", "B", "", "Medium",
         "List", "Confusing lists with tuples and dictionaries"),

        ("Data Types", "MCQ", "What is the output of bool(0)?",
         "True", "False", "0", "Error", "B", "", "Medium",
         "Boolean Conversion", "Misunderstanding truth values"),

        ("Data Types", "MCQ", "Which data type stores key-value pairs?",
         "List", "Tuple", "Dictionary", "String", "C", "", "Medium",
         "Dictionary", "Confusing collection data types"),

        # DATA TYPES - 5 DESCRIPTIVE

        ("Data Types", "Descriptive", "Explain the difference between int and float.",
         "", "", "", "", "", "int stores whole numbers, while float stores decimal numbers.",
         "Easy", "Numeric Types", "Confusing integer and decimal types"),

        ("Data Types", "Descriptive", "What is type conversion in Python? Give an example.",
         "", "", "", "", "", "Type conversion changes a value from one data type to another. Example: int('10').",
         "Easy", "Type Conversion", "Misunderstanding type conversion"),

        ("Data Types", "Descriptive", "Explain the difference between a list and a tuple.",
         "", "", "", "", "", "A list is mutable, while a tuple is immutable.",
         "Medium", "Collections", "Confusing mutable and immutable collections"),

        ("Data Types", "Descriptive", "What are Boolean values in Python?",
         "", "", "", "", "", "Boolean values are True and False and represent logical conditions.",
         "Easy", "Boolean", "Misunderstanding Boolean values"),

        ("Data Types", "Descriptive", "Explain what a dictionary is with an example.",
         "", "", "", "", "", "A dictionary stores key-value pairs. Example: {'name': 'John', 'age': 20}.",
         "Medium", "Dictionary", "Misunderstanding key-value storage"),
                 # OPERATORS - 10 MCQs

        ("Operators", "MCQ", "Which operator is used for exponentiation in Python?",
         "+", "**", "//", "%", "B", "", "Easy",
         "Arithmetic Operators", "Confusing arithmetic operators"),

        ("Operators", "MCQ", "What is the output of 10 // 3?",
         "3.33", "3", "1", "4", "B", "", "Easy",
         "Floor Division", "Confusing floor and normal division"),

        ("Operators", "MCQ", "What is the output of 10 % 3?",
         "3", "1", "0", "3.33", "B", "", "Easy",
         "Modulus", "Misunderstanding remainder operation"),

        ("Operators", "MCQ", "Which operator checks equality?",
         "=", "==", "!=", ">=", "B", "", "Easy",
         "Comparison Operators", "Confusing assignment and equality"),

        ("Operators", "MCQ", "What is the output of 5 + 2 * 3?",
         "21", "11", "15", "10", "B", "", "Medium",
         "Operator Precedence", "Ignoring operator precedence"),

        ("Operators", "MCQ", "Which operator means logical AND?",
         "&", "and", "or", "not", "B", "", "Easy",
         "Logical Operators", "Confusing logical and bitwise operators"),

        ("Operators", "MCQ", "What is the output of 7 > 3?",
         "True", "False", "7", "3", "A", "", "Easy",
         "Comparison Operators", "Misunderstanding comparison results"),

        ("Operators", "MCQ", "What does the += operator do?",
         "Subtracts a value", "Multiplies a value", "Adds and assigns", "Compares values",
         "C", "", "Medium", "Assignment Operators",
         "Misunderstanding compound assignment"),

        ("Operators", "MCQ", "What is the output of not True?",
         "True", "False", "None", "Error", "B", "", "Easy",
         "Logical Operators", "Misunderstanding logical NOT"),

        ("Operators", "MCQ", "Which operator checks whether a value belongs to a sequence?",
         "is", "in", "==", "not", "B", "", "Medium",
         "Membership Operators", "Confusing membership and identity"),

        # OPERATORS - 5 DESCRIPTIVE

        ("Operators", "Descriptive", "Explain arithmetic operators in Python with examples.",
         "", "", "", "", "", "Arithmetic operators perform calculations such as addition (+), subtraction (-), multiplication (*) and division (/).",
         "Easy", "Arithmetic Operators", "Misunderstanding arithmetic operations"),

        ("Operators", "Descriptive", "Explain the difference between == and = in Python.",
         "", "", "", "", "", "= assigns a value, whereas == compares two values for equality.",
         "Easy", "Assignment and Comparison", "Confusing assignment and comparison"),

        ("Operators", "Descriptive", "What is the difference between / and // in Python?",
         "", "", "", "", "", "/ performs normal division, while // performs floor division.",
         "Easy", "Division Operators", "Confusing division operators"),

        ("Operators", "Descriptive", "Explain logical operators with examples.",
         "", "", "", "", "", "Logical operators are and, or and not. They combine or reverse Boolean conditions.",
         "Medium", "Logical Operators", "Misunderstanding logical conditions"),

        ("Operators", "Descriptive", "What are membership operators? Give examples.",
         "", "", "", "", "", "Membership operators in and not in check whether a value exists in a sequence.",
         "Medium", "Membership Operators", "Misunderstanding membership checks"),
                 # CONDITIONALS - 10 MCQs

        ("Conditionals", "MCQ", "Which keyword is used to check a condition in Python?",
         "for", "if", "def", "while", "B", "", "Easy",
         "If Statement", "Confusing conditional and loop keywords"),

        ("Conditionals", "MCQ", "Which keyword is used when the if condition is false?",
         "else", "elif", "break", "continue", "A", "", "Easy",
         "Else Statement", "Misunderstanding else"),

        ("Conditionals", "MCQ", "What is the purpose of elif?",
         "Define a function", "Check another condition", "Repeat a loop", "End a program",
         "B", "", "Easy", "Elif Statement", "Misunderstanding multiple conditions"),

        ("Conditionals", "MCQ", "What is the output of: x = 10; if x > 5: print('Yes')?",
         "No", "Yes", "10", "Error", "B", "", "Easy",
         "If Statement", "Misunderstanding condition evaluation"),

        ("Conditionals", "MCQ", "Which symbol means 'not equal to'?",
         "==", "=", "!=", ">=", "C", "", "Easy",
         "Comparison in Conditions", "Confusing comparison operators"),

        ("Conditionals", "MCQ", "What is the output of: if 0: print('A') else: print('B')?",
         "A", "B", "0", "Error", "B", "", "Medium",
         "Truth Values", "Misunderstanding false-like values"),

        ("Conditionals", "MCQ", "Which keyword combines two conditions where both must be true?",
         "or", "not", "and", "in", "C", "", "Easy",
         "Logical Conditions", "Misunderstanding logical AND"),

        ("Conditionals", "MCQ", "What is the output of: x = 7; print('Even' if x % 2 == 0 else 'Odd')?",
         "Even", "Odd", "7", "Error", "B", "", "Medium",
         "Conditional Expression", "Misunderstanding conditional expressions"),

        ("Conditionals", "MCQ", "What happens if none of the if or elif conditions are true and there is no else?",
         "Program always stops", "No block executes", "An error occurs", "else executes automatically",
         "B", "", "Medium", "Conditional Flow", "Misunderstanding optional else"),

        ("Conditionals", "MCQ", "Which is the correct Python syntax for an if statement?",
         "if x > 5:", "if (x > 5)", "if x > 5 then", "if x > 5 do",
         "A", "", "Easy", "If Syntax", "Misunderstanding Python conditional syntax"),

        # CONDITIONALS - 5 DESCRIPTIVE

        ("Conditionals", "Descriptive", "What is a conditional statement in Python?",
         "", "", "", "", "", "A conditional statement executes different blocks of code based on whether a condition is true or false.",
         "Easy", "Conditional Basics", "Misunderstanding conditional execution"),

        ("Conditionals", "Descriptive", "Explain the difference between if, elif and else.",
         "", "", "", "", "", "if checks the first condition, elif checks additional conditions, and else executes when none of the previous conditions are true.",
         "Easy", "If Elif Else", "Confusing conditional branches"),

        ("Conditionals", "Descriptive", "Write a Python program to check whether a number is even or odd.",
         "", "", "", "", "", "num = 6\nif num % 2 == 0:\n    print('Even')\nelse:\n    print('Odd')",
         "Easy", "Even Odd Condition", "Misunderstanding modulus in conditions"),

        ("Conditionals", "Descriptive", "Explain nested if statements with an example.",
         "", "", "", "", "", "A nested if statement is an if statement inside another if statement. It is used to check multiple levels of conditions.",
         "Medium", "Nested Conditions", "Misunderstanding nested conditions"),

        ("Conditionals", "Descriptive", "How do logical operators help in conditional statements?",
         "", "", "", "", "", "Logical operators and, or and not combine or modify conditions to control program execution.",
         "Medium", "Logical Conditions", "Misunderstanding combined conditions"),
                 # LOOPS - 15 MCQs

        ("Loops", "MCQ", "Which loop is used to iterate over a sequence?",
         "if", "for", "def", "try", "B", "", "Easy",
         "For Loop", "Confusing loops with conditional statements"),

        ("Loops", "MCQ", "Which loop continues while a condition is true?",
         "for", "if", "while", "switch", "C", "", "Easy",
         "While Loop", "Misunderstanding while loop conditions"),

        ("Loops", "MCQ", "What values are generated by list(range(3))?",
         "1, 2, 3", "0, 1, 2", "0, 1, 2, 3", "3", "B", "", "Easy",
         "Range Function", "Misunderstanding range boundaries"),

        ("Loops", "MCQ", "What is the output of: for i in range(3): print(i)?",
         "1 2 3", "0 1 2", "0 1 2 3", "3", "B", "", "Easy",
         "For Loop", "Misunderstanding loop iterations"),

        ("Loops", "MCQ", "Which keyword immediately terminates a loop?",
         "continue", "pass", "break", "return", "C", "", "Easy",
         "Break Statement", "Confusing break and continue"),

        ("Loops", "MCQ", "Which keyword skips the current iteration?",
         "break", "continue", "stop", "exit", "B", "", "Easy",
         "Continue Statement", "Confusing continue and break"),

        ("Loops", "MCQ", "How many times does this loop execute: for i in range(5)?",
         "4", "5", "6", "Infinite", "B", "", "Easy",
         "Range Function", "Incorrectly counting iterations"),

        ("Loops", "MCQ", "What is the output of: for i in range(1, 4): print(i)?",
         "0 1 2 3", "1 2 3", "1 2 3 4", "4", "B", "", "Easy",
         "Range Function", "Misunderstanding start and stop values"),

        ("Loops", "MCQ", "What happens if a while loop condition never becomes false?",
         "It runs once", "It causes an infinite loop", "It gives zero", "It skips the loop",
         "B", "", "Medium", "Infinite Loop", "Misunderstanding loop termination"),

        ("Loops", "MCQ", "Which function is commonly used to generate a sequence of numbers in a for loop?",
         "input()", "type()", "range()", "print()", "C", "", "Easy",
         "Range Function", "Misunderstanding range usage"),

        ("Loops", "MCQ", "What is the output of: for i in range(2): print('Hi')?",
         "Hi", "Hi Hi", "Hi Hi Hi", "Error", "B", "", "Medium",
         "Loop Execution", "Incorrectly counting loop output"),

        ("Loops", "MCQ", "Which loop is suitable when the number of iterations is known?",
         "for loop", "while loop", "if statement", "None", "A", "", "Easy",
         "For Loop", "Confusing for and while loop use"),

        ("Loops", "MCQ", "What does the pass statement do inside a loop?",
         "Terminates the loop", "Skips the whole program", "Acts as a placeholder", "Restarts the loop",
         "C", "", "Medium", "Pass Statement", "Confusing pass with break and continue"),

        ("Loops", "MCQ", "What is the output of: for i in range(2, 8, 2): print(i)?",
         "2 4 6", "2 4 6 8", "1 3 5 7", "2 8", "A", "", "Medium",
         "Range Step", "Misunderstanding range step values"),

        ("Loops", "MCQ", "What is a nested loop?",
         "A loop without a condition", "A loop inside another loop",
         "A loop that never ends", "A loop with break", "B", "", "Medium",
         "Nested Loops", "Misunderstanding nested loop structure"),

        # LOOPS - 5 DESCRIPTIVE

        ("Loops", "Descriptive", "Explain the difference between for and while loops.",
         "", "", "", "", "", "A for loop iterates over a sequence, while a while loop repeats as long as its condition is true.",
         "Easy", "Loop Basics", "Confusing for and while loops"),

        ("Loops", "Descriptive", "Write a Python program to print numbers from 1 to 10 using a for loop.",
         "", "", "", "", "", "for i in range(1, 11):\n    print(i)",
         "Easy", "For Loop", "Misunderstanding range boundaries"),

        ("Loops", "Descriptive", "Explain break and continue with examples.",
         "", "", "", "", "", "break terminates the loop, while continue skips the current iteration and proceeds to the next one.",
         "Medium", "Loop Control", "Confusing break and continue"),

        ("Loops", "Descriptive", "What is a nested loop? Give a simple example.",
         "", "", "", "", "", "A nested loop is a loop inside another loop. Example: for i in range(2):\n    for j in range(2):\n        print(i, j)",
         "Medium", "Nested Loops", "Misunderstanding nested loop execution"),

        ("Loops", "Descriptive", "What is an infinite loop? How can it be avoided?",
         "", "", "", "", "", "An infinite loop runs continuously because its condition never becomes false. It can be avoided by updating the loop variable or ensuring the condition eventually becomes false.",
         "Medium", "Loop Termination", "Misunderstanding loop termination"),
                 # FUNCTIONS - 10 MCQs

        ("Functions", "MCQ", "Which keyword is used to define a function in Python?",
         "function", "def", "define", "fun", "B", "", "Easy",
         "Function Definition", "Confusing function declaration syntax"),

        ("Functions", "MCQ", "What is the purpose of the return statement?",
         "To repeat a loop", "To return a value from a function",
         "To define a variable", "To stop Python", "B", "", "Easy",
         "Return Statement", "Misunderstanding return values"),

        ("Functions", "MCQ", "What is the output of: len('Python')?",
         "5", "6", "7", "Error", "B", "", "Easy",
         "Built-in Functions", "Misunderstanding function outputs"),

        ("Functions", "MCQ", "What do we call the values passed to a function?",
         "Loops", "Arguments", "Conditions", "Operators", "B", "", "Easy",
         "Function Arguments", "Confusing arguments and parameters"),

        ("Functions", "MCQ", "What is a parameter in a function?",
         "A value returned by a function", "A variable listed in the function definition",
         "A loop variable", "A Python keyword", "B", "", "Medium",
         "Function Parameters", "Confusing parameters and arguments"),

        ("Functions", "MCQ", "What happens when a function has no return statement?",
         "It returns 0", "It returns None", "It returns False", "It causes an error",
         "B", "", "Medium", "Return Statement", "Misunderstanding default return values"),

        ("Functions", "MCQ", "Which of these is a function call?",
         "def add():", "add()", "return add", "function add", "B", "", "Easy",
         "Function Calling", "Confusing function definition and function call"),

        ("Functions", "MCQ", "What is the output of: print(abs(-8))?",
         "-8", "8", "0", "Error", "B", "", "Easy",
         "Built-in Functions", "Misunderstanding absolute value"),

        ("Functions", "MCQ", "Which statement sends a result back to the caller?",
         "print", "input", "return", "break", "C", "", "Easy",
         "Return Statement", "Confusing print and return"),

        ("Functions", "MCQ", "What is a local variable?",
         "A variable declared inside a function",
         "A variable available everywhere",
         "A Python keyword", "A variable declared only in a loop",
         "A", "", "Medium", "Variable Scope", "Misunderstanding local scope"),

        # FUNCTIONS - 5 DESCRIPTIVE

        ("Functions", "Descriptive", "What is a function in Python and why is it used?",
         "", "", "", "", "", "A function is a reusable block of code that performs a specific task. It helps reduce repetition and improves code organization.",
         "Easy", "Function Basics", "Misunderstanding function purpose"),

        ("Functions", "Descriptive", "Explain the difference between parameters and arguments.",
         "", "", "", "", "", "Parameters are variables in a function definition, while arguments are actual values passed during a function call.",
         "Easy", "Function Arguments", "Confusing parameters and arguments"),

        ("Functions", "Descriptive", "Write a Python function to add two numbers.",
         "", "", "", "", "", "def add(a, b):\n    return a + b",
         "Easy", "Function Definition", "Misunderstanding function syntax"),

        ("Functions", "Descriptive", "Explain the difference between print() and return.",
         "", "", "", "", "", "print() displays output on the screen, while return sends a value back from a function.",
         "Medium", "Return Statement", "Confusing display and return"),

        ("Functions", "Descriptive", "What is variable scope in Python?",
         "", "", "", "", "", "Variable scope defines where a variable can be accessed. Local variables are defined inside functions, while global variables are defined outside them.",
         "Medium", "Variable Scope", "Misunderstanding local and global scope"),
                 # LISTS - 10 MCQs

        ("Lists", "MCQ", "Which brackets are used to create a list in Python?",
         "()", "[]", "{}", "<>", "B", "", "Easy",
         "List Syntax", "Confusing list and tuple syntax"),

        ("Lists", "MCQ", "What is the index of the first element in a Python list?",
         "1", "0", "-1", "2", "B", "", "Easy",
         "List Indexing", "Misunderstanding zero-based indexing"),

        ("Lists", "MCQ", "Which method adds an element to the end of a list?",
         "remove()", "append()", "pop()", "clear()", "B", "", "Easy",
         "List Methods", "Confusing list methods"),

        ("Lists", "MCQ", "What is the output of len([10, 20, 30])?",
         "2", "3", "10", "30", "B", "", "Easy",
         "List Length", "Misunderstanding list length"),

        ("Lists", "MCQ", "Which method removes an element by its value?",
         "append()", "insert()", "remove()", "sort()", "C", "", "Medium",
         "List Methods", "Confusing remove and pop"),

        ("Lists", "MCQ", "What is the output of [1, 2, 3][1]?",
         "1", "2", "3", "Error", "B", "", "Easy",
         "List Indexing", "Misunderstanding list indexes"),

        ("Lists", "MCQ", "Which method sorts a list in place?",
         "sorted()", "sort()", "reverse()", "order()", "B", "", "Medium",
         "List Sorting", "Confusing sort and sorted"),

        ("Lists", "MCQ", "What does the pop() method do by default?",
         "Adds an element", "Removes and returns the last element",
         "Sorts the list", "Deletes the entire list", "B", "", "Medium",
         "List Methods", "Misunderstanding pop behavior"),

        ("Lists", "MCQ", "Which operator joins two lists?",
         "+", "-", "*", "/", "A", "", "Easy",
         "List Operations", "Misunderstanding list concatenation"),

        ("Lists", "MCQ", "Are Python lists mutable?",
         "Yes", "No", "Only when empty", "Only with strings",
         "A", "", "Easy", "List Mutability", "Misunderstanding mutability"),

        # LISTS - 5 DESCRIPTIVE

        ("Lists", "Descriptive", "What is a list in Python? Give an example.",
         "", "", "", "", "", "A list is an ordered, mutable collection of elements. Example: numbers = [10, 20, 30].",
         "Easy", "List Basics", "Misunderstanding list purpose"),

        ("Lists", "Descriptive", "Explain the difference between append() and insert().",
         "", "", "", "", "", "append() adds an element at the end, while insert() adds an element at a specified index.",
         "Easy", "List Methods", "Confusing append and insert"),

        ("Lists", "Descriptive", "Explain list indexing and slicing with examples.",
         "", "", "", "", "", "Indexing accesses one element, while slicing accesses a range of elements. Example: a[0] and a[1:3].",
         "Medium", "List Indexing", "Misunderstanding indexing and slicing"),

        ("Lists", "Descriptive", "Explain the difference between remove() and pop().",
         "", "", "", "", "", "remove() deletes an element by value, while pop() removes and returns an element by index. Without an index, pop() removes the last element.",
         "Medium", "List Methods", "Confusing remove and pop"),

        ("Lists", "Descriptive", "How can you iterate through a list using a for loop?",
         "", "", "", "", "", "Use a for loop such as: fruits = ['apple', 'banana']\nfor fruit in fruits:\n    print(fruit)",
         "Easy", "List Iteration", "Misunderstanding list iteration"),
                 # STRINGS - 5 MCQs

        ("Strings", "MCQ", "Which symbol is commonly used to create a string in Python?",
         "Quotes", "Square brackets", "Curly brackets", "Parentheses",
         "A", "", "Easy", "String Basics", "Misunderstanding string syntax"),

        ("Strings", "MCQ", "What is the output of len('Python')?",
         "5", "6", "7", "Error",
         "B", "", "Easy", "String Length", "Misunderstanding string length"),

        ("Strings", "MCQ", "Which method converts a string to uppercase?",
         "lower()", "upper()", "capitalize()", "title()",
         "B", "", "Easy", "String Methods", "Confusing string methods"),

        ("Strings", "MCQ", "What is the output of 'Python'[0]?",
         "P", "y", "n", "Error",
         "A", "", "Easy", "String Indexing", "Misunderstanding zero-based indexing"),

        ("Strings", "MCQ", "Which operator joins two strings?",
         "-", "+", "*", "/",
         "B", "", "Easy", "String Concatenation", "Misunderstanding string concatenation"),

        # STRINGS - 5 DESCRIPTIVE

        ("Strings", "Descriptive", "What is a string in Python? Give an example.",
         "", "", "", "", "",
         "A string is a sequence of characters enclosed in quotes. Example: name = 'Python'.",
         "Easy", "String Basics", "Misunderstanding strings"),

        ("Strings", "Descriptive", "Explain string indexing with an example.",
         "", "", "", "", "",
         "String indexing accesses individual characters using their positions. Example: 'Python'[0] returns 'P'.",
         "Easy", "String Indexing", "Misunderstanding string positions"),

        ("Strings", "Descriptive", "Explain the difference between upper() and lower().",
         "", "", "", "", "",
         "upper() converts all letters to uppercase, while lower() converts all letters to lowercase.",
         "Easy", "String Methods", "Confusing case conversion"),

        ("Strings", "Descriptive", "What is string slicing? Give an example.",
         "", "", "", "", "",
         "String slicing extracts a portion of a string. Example: 'Python'[0:3] returns 'Pyt'.",
         "Medium", "String Slicing", "Misunderstanding slice boundaries"),

        ("Strings", "Descriptive", "Are Python strings mutable or immutable? Explain.",
         "", "", "", "", "",
         "Python strings are immutable, meaning their characters cannot be changed directly after creation.",
         "Medium", "String Mutability", "Misunderstanding immutability")
    ]

    for question in questions:
        cursor.execute("""
        INSERT INTO questions
        (topic, question_type, question, option_a, option_b,
         option_c, option_d, correct_answer, sample_answer,
         difficulty, concept_tag, misconception_tag)
        SELECT ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        WHERE NOT EXISTS (
            SELECT 1 FROM questions
            WHERE topic = ? AND question = ?
        )
    """, question + (question[0], question[2]))

    connection.commit()
    connection.close()
    print("Variables questions added successfully!")

if __name__ == "__main__":
    add_questions()
