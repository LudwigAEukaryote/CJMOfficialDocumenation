import sys
import os

#Allow python to interact with the OS
conn = "HelloWorld.cjm"

tokens = []
print("Compiling...")


with open(conn, 'r') as code:
    #Open the file and read it, the computer names it at 'code'
    for line in code:
        if line.strip() == "":
            continue
        ##Check if the line is empty, if it is, skip it
        else:
            line.strip().split()
            tokens.append(line)
            #append only the lines that are not empty 

prec = []
##Hold the the variables and functions that are called before the main functions

comp = []
##Main function

vars = {}
##Defined variables


for line, program in enumerate(tokens):
    #each line is assigned a number
    # each program is the line of code

    if "STORE:" in program:
        if len(program.strip()) + 5 < len("STORE:"):
            print(f"Error: Line {line + 1}: missing variable name")

        elif tokens[line + 1].strip() == "":
            print(f"Error: Line {line + 2}: missing value to store")
        
        elif "->" not in program.strip():
            print("Error: line", str(line + 1) + ": missing '->' ")



        else: 
            vars[program.strip().split()[-1]] = tokens[line + 1].strip()


    if "RUN:" in program:
        if len("output!") == len(tokens[line + 1].strip()):
            print("\n")
            #print empty line like in python



##Assembler Code --> x86
assembler = "assembler.asm"
asm = open(assembler, 'w')
##Allows python to be able to write in the assembly file



asm.write("""; Info---
bits 64
default rel ; allows for adresses to be moved 

""")

asm.write("""section .bss; this will hold varibles

""")

asm.write("""section .data ; this will hold constants --> only moved not changed

""")


for variables in vars.items():
    try:
        int(variables[1])
        asm.write(f"{variables[0]} db {variables[1]} ;declares the variables --> each are a byte in memory\n\n")
    
    except ValueError:
        asm.write(f"""
    {variables[0]} db {variables[1]}, 0 ;declares the variables --> each are a byte in memory

    """)#Checks for a string or an integer
    



asm.write("""section .text ; hold the main function --> assembly logic
global main ; int main in C
extern ExitProcess ; terminal can end Assembly program


extern printf
extern scanf
extern ExitProcess
;pulls these functions from C 
;can read user input
;GCC as linker

main: ; entry port

;creating shadow space --> 32 bytes

\t PUSH rbp ; push the base pointer to the top of the stack
\t MOV rbp, rsp ; move the the stack pointer into the base pointer
\t SUB rsp, 32 ; subtract 32 from the bottom of the stack


""")



ip = 0 # instrcution pointer --> keeps track of the line of code that is being executed

while ip < len(tokens):
    ip += 1#keep track of the lines (starting at 1)
    if tokens[ip-1].strip().startswith("RUN:"):

        #look for the global main function
        
        
        
        if "output!" in tokens[ip].strip():
            arg = ""

            for variables in vars.items():
                
                if tokens[ip].strip().endswith(variables[0]):
                    arg = variables[0] # check for the variable that is going to be printed
                
            #The argument is for the printf function.
            
            asm.write(f"""
        PUSH rbp ; align stack by 16 bytes
        MOV rdi, {arg} ; move the argument into the first register
    call printf ; call the printf function""")
    elif "return 0" in tokens[ip - 1].strip():
        asm.write("XOR rax, rax ; since both are the same thw XOR wil return 0")
        asm.write("CALL ExitProcess")
    


asm.close()#Closes the assembler
print(f"Assembling...")
os.system(f"nasm -f elf64 {assembler}") #run the assembly file --> make sure its executable
print("Linking...")
os.system(f"gcc -o {assembler[:-4]}.exe {assembler[:-4]}.o") # link the assemblt file into an output file
#make the output file executable
print("Running...")
os.system(f"{assembler[:-4]}.exe") #run the output file
print("Done!")

"""
print(tokens)
print(vars)"""



    


        