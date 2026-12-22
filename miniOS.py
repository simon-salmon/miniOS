from datetime import datetime
import os

VERSION = "0.2.1"
KERNEL_VERSION = "20/12/26"
MAX_ATTEMPTS = 3
WIDTH = 46
SEPARATOR = "=" * WIDTH

def main():
    command = ""
    user = "simon"
    password = "1234"
    while command != "end":
        command = input(f"{user}@miniOS>> ").strip().lower()
        if command == "os.help":
            print(os_help())
        elif command == "os.info":
            print(os_info(VERSION, KERNEL_VERSION))
        elif command == "os.update":
            print(os_info(VERSION, KERNEL_VERSION, True))
        elif command == "os.settings":
            print(os_settings())
        elif command == "os.user":
            print(os_user(user, password, MAX_ATTEMPTS))
        elif command == "os.user.change":
            output = os_user(user, password, MAX_ATTEMPTS, "u", True)
            if output:
                user = output
            else:
                print("Failed. Try again later.")
        elif command == "os.user.change.password":
            output = os_user(user, password, MAX_ATTEMPTS, "p", True)
            if output:
                password = output
            else:
                print("Failed. Try again later.")
        elif command == "os.sys":
            print(os_sys(VERSION))
        elif command == "os.clock":
            print(os_clock())
        elif command == "os.clock.date":
            print(os_clock(True))
        elif command == "os.clear":
            os_clear()
        elif command == "end":
            print("Shutting down miniOS...")
            print(f"Goodbye, {user}!")
        elif not command:
            continue
        else:
            print(f"Unknown command '{command}'. Type 'os.help' for assistance.")

def os_info(version, kernel_version, update=False):
    if not update:
        return(
            f"{SEPARATOR}\n"
            f"{'miniOS INFORMATION'.center(WIDTH)}\n"
            f"{SEPARATOR}\n"
            "\n"
            f"  OS Version       {version}\n"
            "  Release          BETA\n"
            f"  Kernel Build     {kernel_version}\n"
            "\n"
            f"{SEPARATOR}\n"
            )
    return (
        f"{SEPARATOR}\n"
        f"{'miniOS UPDATE'.center(WIDTH)}\n"
        f"{SEPARATOR}\n"
        "\n"
        f"Current version  {version} BETA\n"
        "Status           No updates found.\n"
        "\n"
        f"{SEPARATOR}\n"
    )

def os_settings():
    return(
        "\n"
        f"{SEPARATOR}\n"
        f"{'miniOS SETTINGS'.center(WIDTH)}\n"
        f"{SEPARATOR}\n"
        "\n"
        "ACCOUNT SETTINGS\n"
        "  os.user.change           Change username\n"
        "  os.user.change.password  Change password\n"
        "\n"
        "USERNAME REQUIREMENTS\n"
        "  - 3 to 16 characters\n"
        "  - Letters, numbers and underscores only\n"
        "  - At least one letter or number\n"
        "\n"
        "PASSWORD REQUIREMENTS\n"
        "  - At least 8 characters\n"
        "  - At least one uppercase letter\n"
        "  - At least one lowercase letter\n"
        "  - At least one digit\n"
        "\n"
        "ACCOUNT VERIFICATION\n"
        f"  Maximum attempts: {MAX_ATTEMPTS}\n"
        "  Confirmation required for all changes\n"
        "\n"
        "  Changes are lost when miniOS shuts down.\n"
        f"{SEPARATOR}\n"
    )

def os_user(user, password, max_attempts, opt=None, change=False):
    if change:
        verified_input = verify_input(password, max_attempts, opt)
        if verified_input:
            return verified_input
        return False
    return f"The user is {user}."

def os_clear():
    """Clear the terminal."""
    if os.name == "nt":
        os.system("cls")
        return
    os.system("clear")

def os_sys(version):
    """Display system information."""
    return (
        f"{SEPARATOR}\n"
        f"{'miniOS SYSTEM'.center(WIDTH)}\n"
        f"{SEPARATOR}\n"
        "\n"
        "  Status           Running\n"
        "  Environment      Python\n"
        f"  Version          {version} BETA\n"
        "\n"
        f"{SEPARATOR}\n"
    )

def os_clock(date=False):
    """Display current time and date."""
    if date:
        current_date = datetime.now().strftime("%d.%m.%Y")
        return f"The current date is {current_date}"
    time = datetime.now().strftime("%H:%M:%S")
    return f"The current time is {time}"

def verify_input(password, max_attempts=3, input_type="u"):
    """Verify the current user's password."""
    for i in range(1, max_attempts + 1):
        entry = input(f"Enter your password ({i} out of {max_attempts} tries): ")
        if entry == password:
            print("Success")
            for i in range(1, max_attempts + 1):
                value = input("Enter the intended value: ")
                if input_type == "u":
                    validation = validate_user(value)
                if input_type == "p":
                    validation = validate_password(value)
                if validation:
                    for i in range(1, max_attempts + 1):
                        attempt = input(f"Confirm the entered value ({i} out of {max_attempts} tries): ")
                        if value == attempt:
                            print("Success.")
                            return value
                    return False
                else:
                    if input_type == "u":
                        print("Username must be between 3 and 16 characters long and contain only letters, numbers and underscores.")
                        continue
                    print("Password must be at least 8 characters long, and must contain one uppercase letter, one lowercase letter, and one digit.")
                    continue
            return False
    return False

def validate_user(user):
    """Check whether a user meets all requirements."""
    return 3 <= len(user) <= 16 and user.replace("_", "").isalnum()

def validate_password(password):
    """Check whether a password meets all requirements."""
    return (
        len(password) >= 8 
        and any(char.isupper() for char in password) 
        and any(char.islower() for char in password) 
        and any(char.isdigit() for char in password)
    )
    
def os_help():
    return (
        "\n"
        f"{SEPARATOR}\n"
        f"{f'miniOS {VERSION} BETA'.center(WIDTH)}\n"
        f"{SEPARATOR}\n"
        "\n"
        "SYSTEM\n"
        "  os.info                  Show OS information\n"
        "  os.update                Check for updates\n"
        "  os.sys                   Show system status\n"
        "  os.settings              Show settings\n"
        "\n"
        "USER MANAGEMENT\n"
        "  os.user                  Show current user\n"
        "  os.user.change           Change username\n"
        "  os.user.change.password  Change password\n"
        "\n"
        "DATE & TIME\n"
        "  os.clock                 Show current time\n"
        "  os.clock.date            Show current date\n"
        "\n"
        "TERMINAL\n"
        "  os.help                  Show this menu\n"
        "  os.clear                 Clear terminal\n"
        "  end                      Shut down miniOS\n"
        "\n"
        f"{SEPARATOR}\n"
        "  12 available commands\n"
        f"{SEPARATOR}\n"
    )

if __name__ == "__main__":
    main()