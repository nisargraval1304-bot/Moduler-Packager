import os

class Filemodule:
    def CreateFile():
        try:
            target_name = input("Enter the file name : ")
            file_handle = open(target_name, "x")
            file_handle.close()
            
        except:
            print("Something went wrong!")

        else:
            print("File Created Successfully!")

    def writeFile():
        try:
            target_name = input("Enter the file name : ")
            content = input("Enter the data to write : ")
            file_handle = open(target_name, "w")
            file_handle.write(content)
            file_handle.close

        except:
            print("Something went wrong!")

        else:
            print("Data Written Successfully!")

    def readFile():
        try:
            source_name = input("Enter file name : ")
            if os.path.exists(source_name):
                file_handle = open(source_name, "r")
                file_content = file_handle.read()
                file_handle.close()

                print("File Data : \n", file_content, "\n")
            else:
                print("File Not Found!")
        except:
            print("Error Occured!")

    def appendFile():
        try:
            source_name = input("Enter file name: ")
            extra_text = input("Enter data to append: ")
            file_handle = open(source_name, "a")
            file_handle.write("\n" + extra_text)
            file_handle.close()

            print("Data appended successfully!\n")
        except:
            print("Something went wrong while appending to the file.")