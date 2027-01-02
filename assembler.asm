; Info---
    bits 64
    default rel ; allows for adresses to be moved 

    section .bss; this will hold varibles

    section .data ; this will hold constants --> only moved not changed
        Thingy db "I wanna test out comments in CJM", 0 ;declares the variables --> each are a byte in memory

        section .text ; hold the main function --> assembly logic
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

    	 PUSH rbp ; push the base pointer to the top of the stack
    	 MOV rbp, rsp ; move the the stack pointer into the base pointer
    	 SUB rsp, 32 ; subtract 32 from the bottom of the stack


     
                
XOR rcx, rcx ; clear register to be able to get new string every time
                
LEA rcx, Thingy ; load the address of the variable into rcx
                
 CALL printf; call the printf function to print the variableXOR rax, rax ; since both are the same thw XOR wil return 0CALL ExitProcess