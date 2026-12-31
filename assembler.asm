; Info---
    bits 64
    default rel ; allows for adresses to be moved 

    section .bss; this will hold varibles

    section .data ; this will hold constants --> only moved not changed
        Thingy db "I wanna test out comments in CJM", 0 ;declares the variables --> each are a byte in memory

        