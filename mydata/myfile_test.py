 # when dealing with files, one thing to have in mind that involves dealing with files is, opening the file.
 # we use the built in function open(), to open the file, what if the file is not in existence, the mode u are using defines
 # how the file will be handled, whether it exists or not.

 # try example
 # open('filename', 'mode')

 # mode;
   # 1) read(r) ==> you cannot read a file that is not in existence. if u try, u get an error.
# myfile = open('data.txt', 'r')
# print(myfile.read())
# myfile.close()

 # read(r+) ==> you cannot write into a file.

# myfile = open('data.txt', 'r+')
# myfile.write('i like teaching this course')
# myfile.close()

    # 2) write(w) ==> you can write on a file, if the file does not exist, it's automatically created.
# myfile = open('wdata.txt', 'w')
# myfile.write("God is powerful.")
# myfile.close()

    # 3) append(a) ==> u can append data into already existing data in a file. file is auto created.
# myfile = open("adata.txt", 'a')
# myfile.write("great job !!!!!!!!!!!!!!!!!!1")
# myfile.close()

     # 4)  x

