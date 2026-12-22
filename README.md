# miniOS

**v0.2.1-beta** · A Python terminal simulator with 12 commands and a temporary user profile.

I built miniOS to practise Python functions, input validation and control flow. Try changing the username and watch the prompt change on the next line.

## Run locally

Extract the ZIP, open a terminal in the folder containing `miniOS.py` and run `python miniOS.py`. On Windows you can also use `py miniOS.py`. Only the Python 3 standard library is needed.

The demo starts as **simon** with password **1234**. Input is visible on screen. Use made-up credentials only. The profile resets every time you restart the program.

## Try a session

```text
simon@miniOS>> os.user.change
Enter your password (1 out of 3 tries): 1234
Success
Enter the intended value: Hawk_1
Confirm the entered value (1 out of 3 tries): Hawk_1
Success.
Hawk_1@miniOS>> os.user
The user is Hawk_1.
Hawk_1@miniOS>> end
Shutting down miniOS...
Goodbye, Hawk_1!
```

## Command reference

Commands ignore case and surrounding spaces. Passwords and confirmation inputs are case-sensitive.

| Command | Action |
| --- | --- |
| `os.help` | List all commands |
| `os.info` | Display the simulator version and build label |
| `os.update` | Simulate an update check offline |
| `os.sys` | Show the Python session status |
| `os.settings` | Review the account rules |
| `os.user` | Display the current username |
| `os.user.change` | Rename the session user |
| `os.user.change.password` | Change the demo password |
| `os.clock` | Show local time in 24-hour format |
| `os.clock.date` | Show the local date as DD.MM.YYYY |
| `os.clear` | Clear the terminal using cls or clear |
| `end` | Close the session |

## How a change works

1. Enter the current password.
2. Enter a valid replacement. Usernames accept 3–16 letters, numbers or underscores with at least one letter or number. New passwords need at least eight characters with uppercase, lowercase and a digit.
3. Repeat the replacement exactly. Confirmation starts at attempt one even if you corrected several invalid entries.

Each step allows three attempts. Exhausting any step cancels the change and keeps the previous profile. Only the simulated profile changes. Your computer account stays untouched.

## Tests

Run `python -m unittest -v` in the project folder. Tests simulate keyboard input and intercept terminal clearing.
