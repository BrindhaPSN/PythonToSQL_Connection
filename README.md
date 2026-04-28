# Connecting Python to SQL
- To create a virtual env, terminal command: `python3 -m venv nameOfEnv`
- Activate virtual env
    1. Check for bin or scripts inside the env folder
    2. `source nameOfEnv/bin/activate` or `source nameOfEnv/Scripts/activate` or `nameOfEnv/bin/activate` or `nameOfEnv/Scripts/activate`

    ## Why we use virtual env
    - Creates isolated version specific env for projects

    ## Connecting SQL with Python
    - `pip install mysql-connector-python`
    - Once installation is successful. mysql library will be found under labenv/lib

    ## Create .gitignore to hide the virtual environment folders
     - `.gitignore` and put the virtual env relative path `labenv/`

     