# PassGuard

A Python based password strength checker that evaluates password composition and provides
recommendations for creating stronger passwords.

PassGuard is a beginner level cybersecurity project developed to demonstrate fundamental
password security concepts through Python programming. It evaluates passwords based on 
length and character diversity, assigns a strength score, and provides practical recommendations
for improving password strength.

## Project Objective

The objective of PassGuard is to demonstrate how basic password strength assessment works 
using Python.
The project explores how password length, character variety and password composition contribute to password strength. It also demonstrates the use of Python functions, conditional statement, string methods and secure input handling.

## Features

PassGuard includes the following features:

- Evaluates password length: Checks whether a password contains at least 12 characters.

- Detects lowercase and uppercase letters: Identifies lowercase letters (a-z).

- Uppercase detection: Identifies uppercase letters (A-Z).

- Checks for numeric digits: Checks for numerical digit (0-9).

- Identifies special characters: Identifies special characters such as (@,!,#,$)

- Calculates a password strength score out of 5: Assigns a score based on five password requirements.

- Strength Classification: Classifies passwords as Weak, Medium, or Strong.

- Improvement recommendations: Provides recommendations for improving password strength based on missing password requirement.

- Hides password input using Python's `getpass` module.

## Technologies Used

- Python 3: Main programming language.
- getpass: Handles hidden password input.
- Git: Version Control.
- GitHub: Source code hosting and project documentation.
- Visual Studio Code: Development environment.

## Password Scoring System

PassGuard uses a scoring system with a maximum score of five points
```
| Score | Classification |
|-------|----------------|
| 0-2   | Weak           |
| 3-4   | Medium         |
| 5     | Strong         |
```

## Installation and Usage

### Prerequisites

- Python 3 installed.
- Git installed.
- A code editor such as visual studio code.

### Setup

1. Clone the repository.
2. Navigate into the PassGuard project folder.
3. Create a virtual environment.
4. Activate the virtual environment.
5. Run the python program using the command below.

```
python passguard.py
```
6. When the program displays `Enter a password:`, type a sample password.
7. Review the password strength score and recommendations.

Other Commands Used Are:
```
python -m venv venv
```

For Windows:
```
venv\Scripts\activate
```

## Ethical Note 

PassGuard is an educational project developed to demonstrate basic password security concepts.

- Scanning or attacking systems you do not own or have explicit permission to test is illegal.
- PassGuard runs locally on your own machine and does not connect to external systems.
- Only use sample passwords for testing.
- Never enter real or sensitive passwords.
- Passwords are not stored or transmitted by the program.