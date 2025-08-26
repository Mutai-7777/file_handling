#thi is a simple program to demonstrate file handling in python

def file_read_write(): #function to read and write files
    try:

        #create a new file and write some content to it
        with open('about.txt', 'w') as file:
            file.write("Hello, World!\nThis is a sample file.\nHave a great day!")
            file.write("python will make this is easy!")
        #ask a user to input a file name
        input_file_name = input("Enter the file name: ")

        #open the file in read mode
        with open(input_file_name, 'r') as file:
            content = file.read()
            print("File content:")
            print(content)

         #   modify the content (let say i make all text uppercase)
        modified_content = content.upper()


        #write the modified content to a new file
        with open('modified_' + input_file_name, 'w') as file:
            file.write(modified_content)
            print(f"✅ File processed successfully! Modified content saved as '{modified_content}'.")

    except FileNotFoundError:
        print("❌ Error: The file was not found. Please check the filename and try again.") 


    except FileNotFoundError:
        print("❌ Error: The file was not found. Please check the filename and try again.")


    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


            # Run the function
file_read_write()