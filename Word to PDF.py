import os
from docx2pdf import convert

def convert_word_to_pdf(input_path):
    # 1. Verify if the provided path exists
    if not os.path.exists(input_path):
        print("❌ Error: The specified path does not exist.")
        return

    # 2. Check if the input is a single Word file
    if os.path.isfile(input_path) and input_path.endswith('.docx'):
        print(f"📄 Converting single file: {os.path.basename(input_path)}...")
        try:
            # This saves the PDF in the exact same folder with the same name
            convert(input_path)
            print("✅ Conversion complete!")
        except Exception as e:
            print(f"❌ Failed to convert file: {e}")

    # 3. Check if the input is a folder (batch convert)
    elif os.path.isdir(input_path):
        print(f"📂 Scanning folder for Word documents: {input_path}")
        try:
            # Batch converts all .docx files found inside the folder
            convert(input_path)
            print("✅ Batch conversion complete for all .docx files!")
        except Exception as e:
            print(f"❌ Failed during batch conversion: {e}")
            
    else:
        print("❌ Error: Path must be a valid .docx file or a directory.")

# Example usage:
path_to_convert = input("Enter the full path to a Word file or a folder of Word files: ").strip()
convert_word_to_pdf(path_to_convert)
