%include "syscalls.inc"
start:
    mov eax,SYS_PRINT
    mov ebx,message
    int 0x80
    mov eax,SYS_EXIT
    xor ebx,ebx
    int 0x80
message: db "Hello from Mellivora/OS!",13,10,0
