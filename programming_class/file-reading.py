from fileinput import filename


def loop_over_file():
    fh=open("students.txt", mode="r", encoding="utf-8")
    print(fh)

    for line in fh:
        print(line) #creates empty lines because of default print config where end = \
        print(line, end="")
        print(line.strip())


    fh.close()

def readlines():
    fh=open("students.txt")
    lines=fh.readlines() #only first time we use readlines we will get output because there is a cursot that itrerates
    print(lines) #throght the file and then it reaches the edn
    fh.seek(0)#set the cursor back

def read_with_splitlines():
    fh=open("students.txt", mode="r", encoding="utf-8")
    lines=fh.read().splitlines()
    print(lines)
    fh.close()



def input_stats(filename) :
    with open(filename) as fh:
        longest = ""
        for line in fh.readlines():
            if len (line) > len (longest) :
                longest = line

        print ("Longest line =", len (longest) )
        print (longest)



def naive_reading():
    with open("grades.csv") as fh:
        for line in fh:
            entries=line.split(",")
            print(f"{entries[0]} has a grade {entries[-1]}")





def main():
    naive_reading()
if __name__=="__main__":
    main()

