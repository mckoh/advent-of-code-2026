# Advent of Code 2026

I am hosting my solution files for Advent of Code 2026 in this repository. In addition to that, I use the third party library `aocd` to download my puzzle content.

## Setup the Environment

The steps below are written for macOS. If you are on Windows, adapt the shell commands for PowerShell or Command Prompt:

1. Create and activate a **virtual environment** (e.g., using venv or virtualenv):

```bash
python3 -m venv .venv
source .venv/bin/activate

# On Windows PowerShell, activate it using .venv\Scripts\Activate.ps1
```

2. Install the **project dependencies** inside your active virtual environment:

```bash
pip3 install -r requirements.txt
```

3. Retrieve your **Advent of Code session cookie**:
    * Log in at adventofcode.com.
    * Open your browser's Developer Tools (`F12` or `Cmd+Option+I` / `Ctrl+Shift+I`).
    * Navigate to Application (Chrome/Edge) or Storage (Firefox) → Cookies.
    * Copy the value of the `session` cookie.

4. Configure your **Environment file** (This is a good way how you can keep a secret information in your code repository without exposing it to the public. The `.env` file will not by synched with Github as it is excluded by `.gitignore`.):
    * Create a new file named .env in the root of this repository.
    * Add the following line, replacing the placeholder with your copied cookie value:

```txt
AOC_SESSION=<place_holder>
```

