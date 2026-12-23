# Password Generator

A desktop password generator built with Python and Tkinter.

## Features
- Generates random passwords using Python's `secrets` module.
- Password length from 4 to 128 characters.
- Select uppercase, lowercase, numbers and symbols.
- Ensures at least one character from each selected group.
- Copy password to clipboard.
- Show or hide the generated password.
- Basic password-strength indicator.
- Handles invalid settings.

## Requirements
- Python 3.11 or newer
- Tkinter (included with most standard Windows Python installations)

No third-party packages are required.

## Run
Open a terminal in this folder and run:

```bash
python main.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
```text
Password_Generator/
├── main.py
├── password_generator.py
├── README.md
├── requirements.txt
├── screenshots/
└── tests/
    └── test_password.py
```

## Security note
The project uses Python's `secrets` module for password generation. The strength label is a simple educational estimate, not a formal security audit. Do not save generated passwords in screenshots or public repositories.
