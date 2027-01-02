#Allow python to interact with the OS
conn = "AstroMan" + ".cjm"
global error_dect 
error_dect = False

import sys
import os

print("Getting Imports...")

from astroquery.gaia import Gaia
import astropy.units as u
import numpy as np
from astropy.table import Table
from astropy.coordinates import SkyCoord
import math
from astroquery.simbad import Simbad
#AstroPy Imports
Gaia.ROW_LIMIT = 5
#Open the assembler to edit it
assembler = "assembler.asm"
asm = open(assembler, 'w')
##Allows python to be able to write in the assembly file

my_simbad = Simbad()
my_simbad.server = "simbad.harvard.edu"
#Simbad is down, so a workaround is needed to query objects



tokens = []
print("Compiling...")


with open(conn, 'r') as code:
    #Open the file and read it, the computer names it at 'code'
    for line in code:
        line = line.strip()
        tokens.append(line)
    

methods = [x for x in tokens if "CelOb" in x]
print(methods)
#get the query methods in the code and seperate them

#THIS CLASS DOES NOT WORK DUE TO SIMBAD OUTAGES
#Sub Class of the Celstial Object Class
class CelObKnown:

    def __init__(self,name):
        self.name = name
        self.search = methods
        self.all = self.all = Simbad.query_object(self.name)#makes a table of all table attributes
        self.ra = None
        self.dec = None
        self.type = None
        self.parallax = None
        

    def coords(self):
    
                self.ra = self.all[1]
                self.dec = self.all[2]
                        
                

        
        
        
        #Get the RA + Dec of the object, but seperates them

    def con_hr(self,set = "icrs",mes = "deg"):
            
                    coords = SkyCoord(ra = self.ra, dec = self.dec, frame = set, unit = mes)
                                
                    self.ra = coords.ra.icrs.to_string('decimal')
                    self.ra = float(self.ra) / 15
                    
                    self.dec = coords.dec.icrs.to_string('decimal')
                    self.dec = float(self.ra) / 15
                            
                
           

        #convert the coordinates into hour angles, but not using a numpy float for cleaner use
    
    def con_gal(self, set = "icrs", mes = "deg"):
        
                if set == "icrs":
                    coords = SkyCoord(ra = self.ra, dec = self.dec, frame = set, unit = mes)
                    self.ra = coords.ra.galactic
                    self.dec = coords.dec.galactic
                else:
                    coords = SkyCoord(self.ra, self.dec)
                    self.ra = coords.ra.galactic
                    self.dec = coords.dec.galactic
                        
                
            
           
    def con_icrs(self, set = "galactic", mes = "deg"):
        
                if set == "galactic":
                    coords = SkyCoord(ra = self.ra, dec = self.dec, frame = set, unit = mes)
                    self.ra = coords.ra.icrs
                    self.dec = coords.dec.icrs
                else:
                    coords = SkyCoord(self.ra, self.dec)
                    self.ra = coords.ra.galactic
                    self.dec = coords.dec.galactic
                        
                
            

    def get_type(self):
       
                id = self.all[-1]#the last element is the matched ID
                self.type = Simbad.query_tap(f"basic.otype FROM basic WHERE main_id = {id}")[0][0]#get the first and only element of the TAP
                
                        
                
        
    def get_plx(self):
        
                id = self.all[-1]#the last element is the matched ID
                self.type = Simbad.query_tap(f"basic.plx_value FROM basic WHERE main_id = {id}")[0][0]#get the first and only element of the TAP
                            
                        
               
            
 
class CelObUnknown:
    #contains all the properties of a Celestial Object
    def __init__(self):
        self.search = methods
        self.source = "external.gaiaedr3_gcns_main_1"
        self.gaia_id = None
        self.ra = None
        self.dec = None
        self.type = None
        self.parallax = None
        self.res = None
        self.obj = "CelObUnknown"
    
    
    def set_ra(self,ra = 0):
        try:
            self.ra = float(ra)
        except:
             global error_dect
             error_dect = True
        return self.ra
             
              
    
    def set_dec(self,dec = 0):
        try:
            self.dec = float(dec)
        except:
                     global error_dect
                     error_dect = True
        return self.dec

              

    


class Instant:
    def __init__(self,name = "polaris"):
        self.desc = "This is to instantiate the behaviour of the query"
        self.purp = None #this will hold any of the two CelOb objects
        #self.known = CelObKnown(name)
        self.unknown = CelObUnknown()
        self.prev = None
        

    def instant(self,line):
        
        for i in range(len(methods)):

             if "Unknown" in methods[i]:
                if "set" in methods[i]:
                      if "ra" in methods[i]:
                            self.prev = self.unknown.set_ra(methods[i][-2])
                            
                            
                      elif "dec" in methods[i]:
                            self.prev = self.unknown.set_dec(methods[i][-2])
                            
                            
                            
                      
                elif "start" in methods[i]:
                      if "cone" in methods[i]:
                            if "c" in methods[i]:
                                 coords = SkyCoord(ra =self.unknown.ra, dec = self.unknown.dec, unit = "degree")
                                 x = Gaia.cone_search_async(coords, radius = float(methods[i][-2]) * u.degree)
                                 x = x.get_results()
                                 self.prev = x[0]
                                 

            
                                   
                            elif "f" in methods[i]:
                                    coords = SkyCoord(ra =self.unknown.ra, dec = self.unknown.dec, unit = "degree")
                                    x = Gaia.cone_search_async(coords, radius = float(methods[i][-2]) * u.degree)
                                    x = x.get_results()
                                    self.prev = x[-1]


            
                                   
                            elif "f" in methods[i]:
                                    coords = SkyCoord(ra =self.unknown.ra, dec = self.unknown.dec, unit = "degree")
                                    x = Gaia.cone_search_async(coords, radius = float(methods[i][-2]) * u.degree)
                                    x = x.get_results()
                                    self.prev = x[-1]

                else:
                            print(f"Error: line {line + 1}: Attribute Error")
                            global error_dect
                            error_dect = True
                            continue
                
             elif methods[i] == (self.unknown) or methods[i] <= len(self.unknown.obj):
                print(f"Error: line {line+1}: Attribute Error")
                error_dect = True

             
             """
             elif "Known" in methods[i]:
                  if "get" in methods[i]:
                       if "type" in methods[i]:
                            self.known.get_type()
                       elif "plx" in methods[i]:
                            self.known.get_plx()
                  elif "con" in methods[i]:
                    if "icrs" in methods[i]:
                         self.known.con_icrs()
                    elif "gal" in methods[i]:
                         self.known.con_gal()
                    elif "hr" in methods[i]:
                         self.known.con_hr()
                  elif "coords" in methods[i]:
                       self.known.coords()
                  continue
            """
             
        methods.remove(methods[i])
             
        





x = Instant()










    





#Python will ONLY retreive queires from Simbad and Gaia, but will be translated into assembly in order to be used in the terminal


        


        




#exit out of program when there is an error











prec = []
##Hold the the variables and functions that are called before the main functions

comp = []
##Main function

vars = {}
##Defined variables AND reteived info



##Find errors in the code


for line, program in enumerate(tokens):
    #each line is assigned a number
    # each program is the line of code
    if ">>" in program:
        pass
    #Creates comments in the code

    elif "STORE:" in program:
        if program.strip().endswith("->"):
            print(f"Error: Line {line + 1}: missing variable name")
            error_dect = True
            

        elif len(tokens[line + 1].strip()) == 0:
            print(f"Error: Line {line + 2}: missing value to store")
            error_dect = True

        elif "->" not in program.strip():
            print("Error: line", str(line + 1) + ": missing '->' ")
            error_dect = True
            
        else: 
            vars[program.strip().split()[-1]] = tokens[line + 1].strip()


    elif "RUN:" in program:
        if len("output!") == len(tokens[line + 1].strip()):
            print("\n")
            
            #print empty line like in python
        
    
    

    elif "RETV:" in program:
        if program.strip().endswith("->"):
            print(f"Error: Line {line + 1}: missing location")
            error_dect = True

        elif len(tokens[line + 1].strip()) ==0:
            print(f"Error: Line {line + 2}: missing query")
            error_dect = True
        
        elif "->" not in program.strip():
            print("Error: line", str(line + 1) + ": missing '->' ")
            error_dect = True
        elif "CelOb" not in tokens[line + 1].strip():
            print(f"Error: line {line + 1}: syntax error")
            error_dect = True
        else:
            
            x.instant(line)
            prev = x.prev
            
            



            continue
            

        
        
    

    #This condition has to be last or else the computer will read the whitespace and let it assemble with an error
    elif "" in program:
            pass #white space, ignore 



    
    else:
        print(f"Error: Line {line + 1}: Unknown Command '{program.strip()}'")
        error_dect = True
        #If the label is not recognized, print an error message






##Assembler Code --> x86



if not error_dect:
    asm.write("""; Info---
    bits 64
    default rel ; allows for adresses to be moved 

    """)

    asm.write("""section .bss; this will hold varibles

    """)

    asm.write("""section .data ; this will hold constants --> only moved not changed""")

    for variables in vars.items():
        try:
            int(variables[1])
            asm.write(f"{variables[0]} db {variables[1]} ;declares the variables --> each are a byte in memory\n\n")
        
        except ValueError or TypeError:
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

        if tokens[ip-1].strip().startswith("RUN:") or "return 0" not in tokens[ip-1].strip() :
    
            #look for the global main function
            
            
            
            if "output!" in tokens[ip-1].strip():
                arg = ""

                for variables in vars.items():
                    
                    if tokens[ip-1].strip().endswith(variables[0]):
                        arg = variables[0] # check for the variable that is going to be printed
                    
                #The argument is for the printf function.
                
                asm.write(f""" 
                \nXOR rcx, rcx ; clear register to be able to get new string every time
                \nLEA rcx, {arg} ; load the address of the variable into rcx
                \n CALL printf; call the printf function to print the variable""")

        
        
        
        
        elif "return 0" in tokens[ip-1].strip():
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
    print("\n Done!")



print(vars)



    


        