import os
import shutil
import re
import requests

print("⚙️ Task Automation Menu")
print("1. Move all .jpg files to another folder")
print("2. Extract email addresses from a file")
print("3. Scrape webpage title")

choice = input("Enter your choice (1/2/3): ")

# -------------------------------
# TASK 1: Move .jpg files
# -------------------------------
if choice == "1":
    source_folder = input("Enter source folder path: ")
    destination_folder = input("Enter destination folder path: ")

    # Create destination folder if not exists
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    moved_files = 0

    for file in os.listdir(source_folder):
        if file.endswith(".jpg"):
            src_path = os.path.join(source_folder, file)
            dest_path = os.path.join(destination_folder, file)

            shutil.move(src_path, dest_path)
            moved_files += 1

    print(f"✅ {moved_files} .jpg files moved successfully!")

# -------------------------------
# TASK 2: Extract emails
# -------------------------------
elif choice == "2":
    input_file = input("Enter input file name (e.g., data.txt): ")
    output_file = "emails.txt"

    with open(input_file, "r") as file:
        content = file.read()

    # Regex pattern for emails
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", content)

    with open(output_file, "w") as file:
        for email in emails:
            file.write(email + "\n")

    print(f"✅ Extracted {len(emails)} emails and saved to {output_file}")

# -------------------------------
# TASK 3: Scrape webpage title
# -------------------------------
elif choice == "3":
    url = input("Enter website URL: ")

    try:
        response = requests.get(url)
        html = response.text

        # Extract title using regex
        title = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)

        if title:
            webpage_title = title.group(1)
            print("🌐 Page Title:", webpage_title)

            with open("webpage_title.txt", "w") as file:
                file.write(webpage_title)

            print("✅ Title saved to webpage_title.txt")
        else:
            print("❌ Title not found!")

    except Exception as e:
        print("❌ Error:", e)

# -------------------------------
# Invalid choice
# -------------------------------
else:
    print("❌ Invalid choice! Please run again.")