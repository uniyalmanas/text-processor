import os

# Step 1: Check and create folders
def setup_folders():
    if not os.path.exists("data_input"):
        os.mkdir("data_input")
        print("📁 'data_input' folder created. Please add .txt files and run again.")
        return False
    if not os.path.exists("data_output"):
        os.mkdir("data_output")
    return True

# Step 2: Process each text file
def process_file(file_path, output_folder):
    filename = os.path.basename(file_path)
    output_path = os.path.join(output_folder, filename)

    line_count = 0
    word_count = 0
    new_lines = []

    with open(file_path, "r") as file:
        for line in file:
            if line.strip().startswith("#"):
                continue  # Skip comment lines
            line_count += 1
            word_count += len(line.strip().split())
            modified_line = line.replace("temp", "permanent")
            new_lines.append(modified_line)

    with open(output_path, "w") as output_file:
        output_file.writelines(new_lines)

    return filename, line_count, word_count

# Step 3: Write summary
def write_summary(summary_data):
    with open("data_output/summary.txt", "w") as summary:
        summary.write("Summary Report\n")
        summary.write("=================\n")
        for entry in summary_data:
            summary.write(f"Filename: {entry[0]}\n")
            summary.write(f"Line Count (excluding comments): {entry[1]}\n")
            summary.write(f"Word Count (excluding comments): {entry[2]}\n")
            summary.write("------------------\n")

# Main function
def main():
    if not setup_folders():
        return

    summary_data = []
    for filename in os.listdir("data_input"):
        if filename.endswith(".txt"):
            full_path = os.path.join("data_input", filename)
            summary_data.append(process_file(full_path, "data_output"))

    if summary_data:
        write_summary(summary_data)
        print("✅ Processing complete! Check 'data_output' folder.")
    else:
        print("⚠️ No .txt files found in 'data_input'.")

if __name__ == "__main__":
    main()
