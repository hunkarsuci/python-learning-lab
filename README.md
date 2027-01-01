<div align="center">

# Python Learning Lab

**Learn Python by reading, running, and changing real examples.**

[![CI](https://github.com/hunkarsuci/python-learning-lab/actions/workflows/notebooks.yml/badge.svg?branch=main)](https://github.com/hunkarsuci/python-learning-lab/actions/workflows/notebooks.yml?query=branch%3Amain)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/hunkarsuci/python-learning-lab?style=flat&logo=github)](https://github.com/hunkarsuci/python-learning-lab/stargazers)

</div>

A hands-on Python learning repository featuring Jupyter notebooks, short scripts
and exercises. Start with the fundamentals, then build up to advanced concepts
and practical development skills.

## Start here

1. Install Python 3.10 or later.
2. Clone the repository and create an isolated environment:

   ```bash
   git clone https://github.com/hunkarsuci/python-learning-lab.git
   cd python-learning-lab
   python -m venv .venv
   ```

3. Activate the environment:

   | Windows (PowerShell) | macOS / Linux |
   | --- | --- |
   | `.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |

4. Install dependencies and open JupyterLab:

   ```bash
   python -m pip install -r requirements.txt
   python -m jupyterlab
   ```

Run the cells in order and experiment with each example. Some lessons intentionally
ask for keyboard input.

## Learning roadmap

### 1 · Foundations

| Lesson | What you will practice |
| --- | --- |
| [Python Basics](Python_Basics.ipynb) | Values, operators, strings and collections |
| [Python Basics II](Python_Basics_II.ipynb) | Control flow, loops, functions and scope |

### 2 · Advanced Python

| Lesson | What you will practice |
| --- | --- |
| [Object-Oriented Programming](Advanced_Python_OOP.ipynb) | Classes, inheritance, polymorphism and MRO |
| [Functional Programming](Advanced_Python_FunctionalProgramming.ipynb) | Pure functions, map/filter/reduce and comprehensions |
| [Decorators](Advanced_Python_Decorators.ipynb) | Higher-order functions and decorators |
| [Error Handling](Advanced_Python_Error_Handling.ipynb) | Exceptions, try/except and cleanup |
| [Generators](Advanced_Python_Generators.ipynb) | Iterators, yield and memory-efficient iteration |

### 3 · Practical Python

| Lesson | What you will practice |
| --- | --- |
| [Modules and Packages](Modules%20in%20Python/) | Imports, reusable functions and the standard library |
| [File Input and Output](File_Input_and_Output/) | File reading, context managers and error handling |
| [Regular Expressions](Regular_Expressions.ipynb) | Pattern matching and text validation |
| [Testing](Testing/) | Unit tests, assertions, setup and teardown |

## Practice projects

| Exercise | Run from the repository root |
| --- | --- |
| [Number guessing game](Modules%20in%20Python/randomgame.py) | `python "Modules in Python/randomgame.py"` |
| [File reading](File_Input_and_Output/FileOpenClose.py) | `python File_Input_and_Output/FileOpenClose.py` |
| [Context managers](File_Input_and_Output/FileReadWriteAppend.py) | `python File_Input_and_Output/FileReadWriteAppend.py` |
| [Japanese translation](File_Input_and_Output/ExerciseTranslator.py) | `python File_Input_and_Output/ExerciseTranslator.py` |
| [Standard library notebook](Modules%20in%20Python/test.ipynb) | Open in JupyterLab |

The translation example requires an internet connection and writes its result to
`test-ja.txt`. The debugging example intentionally pauses in the debugger.

## Repository layout

```text
python-learning-lab/
├── Python_Basics*.ipynb           # Fundamentals
├── Advanced_Python_*.ipynb        # Advanced topics
├── Regular_Expressions.ipynb
├── Modules in Python/            # Modules and practice scripts
├── File_Input_and_Output/        # Working with files
├── Testing/                     # Unit testing examples
├── tools/                       # Notebook validation
├── .github/workflows/            # Continuous integration
└── requirements.txt
```

Sample text and image-processing outputs are also retained in the repository.

## Quality checks

Run these commands from the repository root:

```bash
python tools/validate_notebooks.py
python -m compileall -q tools Testing File_Input_and_Output "Modules in Python"
python -m unittest discover -s Testing -p "test*.py" -v
```

GitHub Actions runs these checks on pushes and pull requests using Python 3.10
and 3.12. Notebook validation checks structure and syntax, not the runtime
behavior of every example.

## Contributing

Corrections, clearer explanations, exercises and new examples are welcome.
See [CONTRIBUTING.md](CONTRIBUTING.md), [PUBLISHING.md](PUBLISHING.md)
and the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

This project is available under the [MIT License](LICENSE).
