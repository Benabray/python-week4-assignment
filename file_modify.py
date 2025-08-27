def modify_content(content):
    return content.upper()
try:
    with open("input.txt","r") as infile:
        original=infile.read()
        modified=modify_content(original)
    with open("external.txt","w") as outfile:
        outfile.write(modified)
        print("file modified and saved as external.txt")
except FileNotFoundError:
    print("error: input.text not found")
except Exception as e:
    print(f"unexpected error: {e}")            