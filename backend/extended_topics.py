"""Additional Python topic question bank for AdaptIQ."""
from database import get_db_connection

# Each topic has 10 MCQs and 5 descriptive questions. Answers are kept in the DB.
BANK = {
    "Tuples": [
        ("Which brackets are commonly used to create a tuple?", "[]", "{}", "()", "<>" , "C", "Tuple syntax", "Confusing tuple and list syntax"),
        ("Which statement creates a one-item tuple?", "x = (5)", "x = (5,)", "x = [5]", "x = {5}", "B", "Single-item tuple", "Missing the comma in a one-item tuple"),
        ("Are tuples mutable?", "Yes", "No", "Only numbers", "Only strings", "B", "Tuple immutability", "Assuming tuples can be changed"),
        ("What is the output of len((2, 4, 6))?", "2", "3", "4", "6", "B", "Tuple length", "Miscounting tuple elements"),
        ("How do you access the first element of t = (10, 20)?", "t[1]", "t[0]", "t(0)", "t.first", "B", "Tuple indexing", "Forgetting zero-based indexing"),
        ("Which method returns the number of occurrences of a value?", "index()", "count()", "append()", "sort()", "B", "Tuple methods", "Confusing count and index"),
        ("Which method returns the index of a value in a tuple?", "count()", "find()", "index()", "search()", "C", "Tuple methods", "Choosing a string method for tuples"),
        ("Can a tuple contain values of different data types?", "No", "Yes", "Only two types", "Only numbers", "B", "Mixed values", "Assuming tuples require one data type"),
        ("What does tuple([1, 2]) produce?", "[1, 2]", "(1, 2)", "{1, 2}", "Error", "B", "Tuple conversion", "Misunderstanding type conversion"),
        ("Which operation is valid for tuples?", "t.append(4)", "t[0] = 9", "t + (4,)", "t.remove(1)", "C", "Tuple operations", "Assuming tuples support list mutation"),
    ],
    "Dictionaries": [
        ("Which syntax creates an empty dictionary?", "[]", "()", "{}", "set()", "C", "Dictionary syntax", "Confusing dictionaries with lists and sets"),
        ("A dictionary stores data as:", "Indexes only", "Key-value pairs", "Unordered characters", "Rows only", "B", "Key-value pairs", "Misunderstanding dictionary structure"),
        ("How do you access the value for key 'name' in d?", "d.name", "d['name']", "d(name)", "d->name", "B", "Dictionary access", "Using attribute access for dictionary keys"),
        ("Which method safely returns a value for a key that may be absent?", "get()", "append()", "add()", "push()", "A", "get method", "Ignoring missing-key handling"),
        ("Which method returns all dictionary keys?", "values()", "items()", "keys()", "all()", "C", "Dictionary methods", "Confusing keys and values"),
        ("What does d.items() return?", "Only keys", "Only values", "Key-value pairs", "A sorted list", "C", "Dictionary methods", "Misunderstanding items()"),
        ("Which statement updates key 'age' to 20?", "d.add('age',20)", "d['age']=20", "d.age(20)", "d.insert(20)", "B", "Updating dictionaries", "Using set methods on dictionaries"),
        ("Can dictionary values be duplicated?", "No", "Yes", "Only strings", "Only integers", "B", "Dictionary values", "Confusing unique keys with values"),
        ("What happens if a key is repeated in a dictionary literal?", "Both entries remain", "The later value replaces the earlier one", "Python always crashes", "It becomes a list", "B", "Unique keys", "Assuming duplicate keys are retained"),
        ("Which method removes and returns a value for a specified key?", "pop()", "clear()", "copy()", "update()", "A", "Dictionary removal", "Confusing dictionary pop with list remove"),
    ],
    "Sets": [
        ("Which built-in type stores unique elements?", "list", "tuple", "set", "str", "C", "Set basics", "Assuming sets retain duplicates"),
        ("Which creates an empty set?", "{}", "[]", "set()", "()", "C", "Empty set", "Confusing empty set and dictionary syntax"),
        ("What happens when a duplicate is added to a set?", "It is stored twice", "It is ignored", "The set is deleted", "An error always occurs", "B", "Set uniqueness", "Expecting duplicate values"),
        ("Which method adds one element to a set?", "append()", "add()", "insert()", "push()", "B", "Set methods", "Confusing set and list methods"),
        ("Which operator performs set union?", "&", "|", "-", "%", "B", "Set union", "Confusing union and intersection"),
        ("Which operator performs set intersection?", "|", "&", "+", "//", "B", "Set intersection", "Confusing intersection and union"),
        ("Which operator gives elements in A but not in B?", "A | B", "A & B", "A - B", "A ^ B", "C", "Set difference", "Misunderstanding set difference"),
        ("Are sets indexed?", "Yes, from zero", "No", "Only when sorted", "Only strings are indexed", "B", "Set indexing", "Assuming sets are sequences"),
        ("Which method removes an element without raising an error if absent?", "remove()", "discard()", "popitem()", "delete()", "B", "Set removal", "Confusing remove and discard"),
        ("What does len({1, 1, 2, 3}) return?", "4", "3", "2", "1", "B", "Set length", "Counting duplicate set values"),
    ],
    "File Handling": [
        ("Which function opens a file in Python?", "file()", "open()", "read()", "load()", "B", "Opening files", "Confusing file operations"),
        ("Which mode opens a file for reading?", "'w'", "'a'", "'r'", "'x'", "C", "File modes", "Confusing file modes"),
        ("Which mode appends content to the end of a file?", "'r'", "'w'", "'a'", "'x'", "C", "Append mode", "Confusing append and write modes"),
        ("What does the with statement help ensure when working with files?", "File is automatically closed", "File is encrypted", "File is deleted", "File is renamed", "A", "Context manager", "Forgetting resource cleanup"),
        ("Which method reads the entire file content?", "write()", "read()", "close()", "seek()", "B", "Reading files", "Confusing read and write"),
        ("Which method writes text to a file?", "read()", "write()", "input()", "appendline()", "B", "Writing files", "Confusing file writing methods"),
        ("What does mode 'w' do when the file already exists?", "Appends", "Overwrites its content", "Reads only", "Creates a folder", "B", "Write mode", "Assuming write mode always appends"),
        ("Which method closes an opened file?", "end()", "stop()", "close()", "finish()", "C", "Closing files", "Using a nonexistent close method"),
        ("Which method reads one line at a time?", "readline()", "readall()", "write()", "lines()", "A", "Line reading", "Confusing readline and readlines"),
        ("Which exception commonly occurs when opening a missing file for reading?", "ValueError", "FileNotFoundError", "IndexError", "KeyError", "B", "File exceptions", "Misidentifying file errors"),
    ],
    "Exception Handling": [
        ("Which block handles an exception?", "try", "except", "finally", "raise", "B", "Exception handling", "Confusing try and except roles"),
        ("Which keyword begins code that may raise an exception?", "catch", "try", "error", "handle", "B", "Try block", "Using keywords from other languages"),
        ("Which block normally executes whether an exception occurs or not?", "except", "else", "finally", "raise", "C", "Finally block", "Misunderstanding finally"),
        ("Which keyword manually triggers an exception?", "throw", "raise", "except", "assert", "B", "Raising exceptions", "Using throw instead of raise"),
        ("What exception can occur when dividing an integer by zero?", "TypeError", "ZeroDivisionError", "NameError", "KeyError", "B", "Built-in exceptions", "Misidentifying arithmetic exceptions"),
        ("Can one try block have multiple except blocks?", "No", "Yes", "Only two", "Only with finally", "B", "Multiple handlers", "Assuming only one exception can be handled"),
        ("What does the else block do in try-except?", "Runs if no exception occurs", "Always runs first", "Runs only after finally", "Raises an exception", "A", "Else block", "Misunderstanding try-else"),
        ("Which exception is raised when a name is not defined?", "NameError", "IndexError", "ImportError", "OSError", "A", "NameError", "Confusing undefined names with indexes"),
        ("What is the purpose of a custom exception?", "To define application-specific errors", "To speed up loops", "To create files", "To declare variables", "A", "Custom exceptions", "Misunderstanding exception classes"),
        ("Which class is commonly used as the base for user-defined exceptions?", "BaseException only", "Exception", "ValueError only", "Runtime", "B", "Custom exception classes", "Choosing the wrong base class"),
    ],
    "Object-Oriented Programming": [
        ("Which keyword defines a class in Python?", "object", "class", "defclass", "struct", "B", "Class definition", "Confusing class and function syntax"),
        ("An object is best described as:", "An instance of a class", "A Python comment", "A module only", "A loop", "A", "Objects", "Confusing classes and objects"),
        ("Which method is commonly used to initialize an object?", "start()", "__init__()", "main()", "__newvalue__()", "B", "Constructor", "Misunderstanding object initialization"),
        ("What does self refer to in an instance method?", "The current instance", "The parent folder", "The class name string", "A global variable", "A", "Self parameter", "Misunderstanding self"),
        ("Which OOP concept allows a class to reuse another class's features?", "Encapsulation", "Inheritance", "Iteration", "Compilation", "B", "Inheritance", "Confusing inheritance with encapsulation"),
        ("Bundling data and methods in a class is associated with:", "Encapsulation", "Recursion", "Casting", "Iteration", "A", "Encapsulation", "Misunderstanding encapsulation"),
        ("Which concept allows the same interface to have different implementations?", "Polymorphism", "Indexing", "Slicing", "Serialization", "A", "Polymorphism", "Misunderstanding polymorphism"),
        ("Which function checks whether an object belongs to a class?", "typecheck()", "isinstance()", "classof()", "belongs()", "B", "Type checking", "Using a nonexistent type-check function"),
        ("In Python, a subclass can access inherited public methods from its:", "Parent class", "Unrelated module only", "Loop", "Dictionary key", "A", "Inherited methods", "Misunderstanding inheritance"),
        ("Which decorator commonly defines a class method?", "@staticmethod", "@classmethod", "@property", "@method", "B", "Class methods", "Confusing method decorators"),
    ],
    "Modules and Packages": [
        ("Which keyword imports a module?", "include", "using", "import", "require", "C", "Importing modules", "Using syntax from other languages"),
        ("Which statement imports only sqrt from math?", "import sqrt", "from math import sqrt", "include math.sqrt", "math using sqrt", "B", "Selective imports", "Confusing import forms"),
        ("What is a Python module?", "A Python file containing code", "A loop", "A database row", "A variable type", "A", "Modules", "Misunderstanding modules"),
        ("What is a package generally used for?", "Organizing related modules", "Storing one integer", "Replacing functions", "Running loops", "A", "Packages", "Confusing packages and modules"),
        ("Which command installs a package from PyPI?", "python add", "pip install", "pip run", "import install", "B", "Package installation", "Confusing import and installation"),
        ("What is an alias in an import statement?", "An alternate name", "A syntax error", "A file extension", "A class constructor", "A", "Import aliases", "Misunderstanding aliases"),
        ("Which alias imports pandas as pd?", "import pandas as pd", "from pd import pandas", "alias pandas pd", "include pandas:pd", "A", "Import aliases", "Incorrect alias syntax"),
        ("What does __name__ == '__main__' commonly check?", "Whether a file is run directly", "Whether a list is empty", "Whether Python is installed", "Whether a module is missing", "A", "Main guard", "Misunderstanding the main guard"),
        ("Which tool is commonly used to manage Python package dependencies?", "pip", "print", "range", "len", "A", "Package management", "Confusing built-ins and package tools"),
        ("What does import math make available?", "The math module namespace", "Every package on the computer", "Only the print function", "A database", "A", "Module namespace", "Misunderstanding module imports"),
    ],
    "List Comprehensions": [
        ("A list comprehension creates a:", "List", "Tuple", "File", "Class", "A", "Comprehension basics", "Confusing list comprehensions with generators"),
        ("What is [x*x for x in range(3)]?", "[0, 1, 4]", "[1, 4, 9]", "[0, 1, 2]", "[3, 3, 3]", "A", "Comprehension output", "Misreading range boundaries"),
        ("Which keyword filters values in a comprehension?", "where", "if", "filter", "when", "B", "Comprehension filtering", "Using SQL-style filtering syntax"),
        ("What does [x for x in nums if x > 0] select?", "Positive values", "Negative values", "All values doubled", "Only the first value", "A", "Filtering", "Misunderstanding the condition"),
        ("Which part specifies the source iterable?", "for x in iterable", "if condition", "the brackets only", "return", "A", "Iterable clause", "Misunderstanding comprehension structure"),
        ("Can a list comprehension include an expression?", "Yes", "No", "Only strings", "Only numbers", "A", "Comprehension expressions", "Assuming comprehensions only copy values"),
        ("What does [c.upper() for c in ['a','b']] produce?", "['A', 'B']", "['a', 'b']", "'AB'", "Error", "A", "Transforming elements", "Confusing map-like transformations"),
        ("Which is a valid list comprehension?", "[x for x in range(5)]", "(x for x in range(5)) as list", "for x in range(5): [x]", "[for x in range(5)]", "A", "Syntax", "Misplacing the expression and for clause"),
        ("A nested list comprehension can be used to:", "Flatten or build nested lists", "Declare a class", "Open a file only", "Catch exceptions", "A", "Nested comprehensions", "Underestimating nested iteration"),
        ("What is the result of [x for x in range(5) if x % 2 == 0]?", "[0, 2, 4]", "[1, 3]", "[2, 4]", "[0, 1, 2, 3, 4]", "A", "Filtering even values", "Confusing even and odd conditions"),
    ],
}

DESCRIPTIVE = {
    "Tuples": [
        ("What is a tuple in Python? Give an example.", "A tuple is an ordered, immutable collection. Example: point = (3, 5)."),
        ("Explain tuple indexing and negative indexing.", "Tuple indexing accesses elements by position starting at zero; negative indexes count from the end, such as t[-1]."),
        ("How can you create a one-element tuple?", "Use a trailing comma, for example: single = (5,)."),
        ("Differentiate a list and a tuple.", "Lists are mutable and use square brackets; tuples are immutable and commonly use parentheses."),
        ("Explain count() and index() tuple methods.", "count(value) returns how often a value occurs; index(value) returns its first position."),
    ],
    "Dictionaries": [
        ("What is a dictionary? Give an example.", "A dictionary stores key-value pairs. Example: student = {'name': 'Asha', 'age': 20}."),
        ("Explain how to add or update a dictionary value.", "Assign through a key, such as student['age'] = 21; this adds the key if it is new."),
        ("Differentiate keys() and values().", "keys() returns dictionary keys, while values() returns the corresponding values."),
        ("What is the use of get() in a dictionary?", "get(key, default) safely retrieves a value and can return a default when the key is missing."),
        ("How do you iterate through key-value pairs?", "Use for key, value in data.items(): and process each pair inside the loop."),
    ],
    "Sets": [
        ("What is a set in Python?", "A set is an unordered collection of unique elements, created with braces or set()."),
        ("Explain union and intersection with operators.", "Union combines elements using |; intersection finds common elements using &."),
        ("Differentiate remove() and discard().", "remove() raises KeyError if an item is absent; discard() does not."),
        ("Why are sets useful for removing duplicates?", "A set stores only unique values, so converting a list to a set removes duplicate entries."),
        ("Explain set difference with an example.", "A - B returns elements present in A but not in B; for example {1,2} - {2} gives {1}."),
    ],
    "File Handling": [
        ("Explain how to open and close a file in Python.", "Use open(path, mode) to open a file and close() to close it; a with statement closes it automatically."),
        ("Differentiate read(), readline() and readlines().", "read() reads all content, readline() reads one line, and readlines() returns lines in a list."),
        ("Explain the modes r, w and a.", "r reads, w writes and truncates existing content, and a appends to the end of a file."),
        ("Why is the with statement recommended for files?", "It manages the file context and ensures the file is closed even if an exception occurs."),
        ("How can you handle a missing file?", "Use try-except to catch FileNotFoundError and provide a useful message or fallback."),
    ],
    "Exception Handling": [
        ("What is an exception in Python?", "An exception is an error event that interrupts normal program flow, such as ZeroDivisionError."),
        ("Explain try and except blocks with their purpose.", "Place risky code in try and handle matching errors in except so the program can respond safely."),
        ("What is the purpose of finally?", "finally contains cleanup code that runs whether an exception occurs or not."),
        ("Differentiate else and finally in exception handling.", "else runs when the try block has no exception; finally runs regardless of whether an exception occurred."),
        ("How do you raise an exception manually?", "Use raise, for example: raise ValueError('Invalid age')."),
    ],
    "Object-Oriented Programming": [
        ("What are classes and objects?", "A class is a blueprint defining attributes and methods; an object is an instance created from that class."),
        ("Explain the purpose of __init__() and self.", "__init__() initializes a new instance; self refers to the current instance and accesses its attributes and methods."),
        ("What is inheritance? Give a simple example.", "Inheritance lets a child class reuse a parent class's features, such as class Dog(Animal)."),
        ("Explain encapsulation and polymorphism.", "Encapsulation groups data and methods; polymorphism lets different object types respond through a common interface."),
        ("Differentiate an instance method and a class method.", "An instance method receives self and works with an object; a class method uses @classmethod and receives cls."),
    ],
    "Modules and Packages": [
        ("Describe a Python module and give its use.", "A module is a Python file containing reusable code such as functions, classes, and variables."),
        ("Differentiate a module and a package.", "A module is a Python file; a package organizes related modules in a directory structure."),
        ("Explain import and from-import statements.", "import math imports the module namespace; from math import sqrt imports a selected name directly."),
        ("What is the purpose of pip?", "pip installs and manages Python packages, commonly from the Python Package Index."),
        ("Explain the __name__ == '__main__' guard.", "It runs a code block only when the file is executed directly, not when imported as a module."),
    ],
    "List Comprehensions": [
        ("What is a list comprehension? Give an example.", "It is a concise way to build a list, such as squares = [x*x for x in range(5)]."),
        ("How do you filter values in a list comprehension?", "Add an if condition after the iterable, for example [x for x in nums if x > 0]."),
        ("Explain how a list comprehension transforms values.", "The expression before for is evaluated for each item, allowing values to be changed while building a list."),
        ("Write a comprehension to create a list of even numbers from 0 to 8.", "evens = [x for x in range(9) if x % 2 == 0]."),
        ("What is a nested list comprehension?", "It contains multiple for clauses and can build nested structures or flatten nested iterables."),
    ],
}


def add_extended_questions():
    with get_db_connection() as connection:
        for topic, mcqs in BANK.items():
            for question, a, b, c, d, correct, concept, misconception in mcqs:
                connection.execute(
                    """INSERT INTO questions
                    (topic, question_type, question, option_a, option_b, option_c, option_d,
                     correct_answer, sample_answer, difficulty, concept_tag, misconception_tag)
                    SELECT ?, 'MCQ', ?, ?, ?, ?, ?, ?, '', 'Easy', ?, ?
                    WHERE NOT EXISTS (SELECT 1 FROM questions WHERE topic=? AND question=?)""",
                    (topic, question, a, b, c, d, correct, concept, misconception, topic, question),
                )
            for question, answer in DESCRIPTIVE[topic]:
                connection.execute(
                    """INSERT INTO questions
                    (topic, question_type, question, option_a, option_b, option_c, option_d,
                     correct_answer, sample_answer, difficulty, concept_tag, misconception_tag)
                    SELECT ?, 'Descriptive', ?, '', '', '', '', '', ?, 'Easy', ?, ?
                    WHERE NOT EXISTS (SELECT 1 FROM questions WHERE topic=? AND question=?)""",
                    (topic, question, answer, topic + " concepts", "Review the key concept", topic, question),
                )
    print(f"Added/verified {len(BANK)} additional Python topics.")
