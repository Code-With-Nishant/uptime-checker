# Uptime Checker

A beginner-friendly Python command-line tool that reads website URLs from `sites.txt`, checks each website, and displays its HTTP status and response time in milliseconds.

## Features

- Reads URLs from `sites.txt` so you can change the websites without editing Python code.
- Reports each website as `UP` or `DOWN`.
- Displays the HTTP status code and response time in milliseconds.
- Uses a 5-second timeout and handles request errors so one unreachable website does not stop the other checks.
- Exits with code `1` if any website is down, or `0` if all websites are up.
- Supports optional JSON output with `--json`.

## Requirements

- Python 3.9 or newer
- Git
- An internet connection

## Installation on Windows (PowerShell)

1. Open PowerShell in this project folder.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, you can run the script without activating the environment by using `.\.venv\Scripts\python.exe` in place of `python` in the commands below.

3. Install the dependency:

   ```powershell
   python -m pip install -r requirements.txt
   ```

## Configure websites

Edit `sites.txt`. Put one complete URL on each line, including `https://`. Blank lines and lines beginning with `#` are ignored.

The sample file includes an intentionally invalid `.invalid` domain. It should be reported as `DOWN`; remove that line when you want to test a list where every website is expected to be up.

## Run the checker

Table output:

```powershell
python check.py
```

JSON output (stretch goal):

```powershell
python check.py --json
```

A response with an HTTP status code from `200` through `399` is treated as `UP`. A status code of `400` or higher, a timeout, or a connection/request error is treated as `DOWN`.

## Check the exit code on Windows

In PowerShell, run the script and then read `$LASTEXITCODE`:

```powershell
python check.py
$LASTEXITCODE
```

In Windows Command Prompt (cmd), use:

```cmd
python check.py
echo %errorlevel%
```

The expected exit code is `1` while the sample invalid URL remains in `sites.txt`. After removing it, the exit code should be `0` provided all remaining websites respond with status codes below `400`.

## Example output

The exact response times and website results vary. A typical run looks like this:

```text
+-----------------------------------------------+--------+------+-----------+
| WEBSITE                                       | STATUS | HTTP | TIME (ms) |
+-----------------------------------------------+--------+------+-----------+
| https://www.google.com                        | UP     | 200  | 145.32    |
| https://www.github.com                        | UP     | 200  | 231.18    |
| https://this-website-does-not-exist.invalid   | DOWN   | -    | 22.67     |
+-----------------------------------------------+--------+------+-----------+
Error for https://this-website-does-not-exist.invalid: ...
```

## Screenshot for submission

1. Run `python check.py` in the VS Code terminal or PowerShell.
2. Take a screenshot showing the command and the output table.
3. Save it as `screenshots/output.png`.
4. Add this image reference to the README so the screenshot appears on GitHub:

   `![Uptime Checker output](screenshots/output.png)`

   ![Uptime Checker output](screenshots/output.png)

## Git workflow

Create an empty GitHub repository named `uptime-checker` (do not initialize it with a README, license, or `.gitignore` if you plan to clone it first). Then clone it:

```powershell
cd H:\DEVOPS
git clone https://github.com/YOUR-USERNAME/uptime-checker.git
cd uptime-checker
```

Copy the project files into the cloned `uptime-checker` folder, then make small commits. For example:

```powershell
git status
git add .gitignore sites.txt requirements.txt
git commit -m "chore: add project configuration"

git add check.py
git commit -m "feat: add website uptime checks"

git add README.md screenshots/.gitkeep
git commit -m "docs: add setup and usage guide"
```

After saving your screenshot as `screenshots/output.png`, run:

```powershell
git add screenshots/output.png
git commit -m "docs: add uptime checker output screenshot"
git push -u origin main
```

If your local branch is named `master`, use `git push -u origin master` instead. Check the branch name with `git branch --show-current`.

## Project files

```text
uptime-checker/
├── .gitignore
├── README.md
├── check.py
├── requirements.txt
├── sites.txt
└── screenshots/
    └── .gitkeep
```
