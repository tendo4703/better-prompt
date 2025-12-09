import os
import sys
import shutil


def main():
    NC = "\033[0m"
    CYAN = "\033[0;36m"
    prompt = sys.argv[1] if len(sys.argv) > 1 else "shaawww"

    home = os.environ.get("HOME")
    bashrc_path = os.path.join(home, ".bashrc")

    backup_path = bashrc_path + ".backup"
    if not os.path.exists(backup_path):
        shutil.copy2(bashrc_path, backup_path)
        print(f"[+] Backup created at {backup_path}")

    with open(bashrc_path, "r") as f:
        content = f.read()

    start_marker = "# >>> custom prompt start >>>"
    end_marker = "# <<< custom prompt end <<<"

    if start_marker in content and end_marker in content:
        before = content.split(start_marker)[0]
        after = content.split(end_marker)[-1]
        content = before + after

    new_prompt = f'{start_marker}\nPS1="$ {CYAN}{prompt}{NC} > "\n{end_marker}\n'

    # Append new section to .bashrc
    with open(bashrc_path, "w") as f:
        f.write(content.strip() + "\n\n" + new_prompt)

    print(f"[+] Custom prompt '{prompt}' added to .bashrc")
    print("[*] Run 'source ~/.bashrc' to apply changes.")


if __name__ == "__main__":
    main()
