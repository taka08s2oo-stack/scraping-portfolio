#include <stdio.h>
int main(void) {
    int dx, dy, i;

    dy=3453;

    for(i=0;i<20;i++) {
        printf("(%d) Input Number :",i+1);
        fflush(stdout);
        scanf("%d",&dx);

        if (dx>dy)
            printf("Too big!Retry.\n");
        else if (dx<dy)
            printf("Too small!Retry.\n");
        else{
            printf("Good!Right numaber!\n");
            break;
        }
    }
    switch(i) {
        case 20:
        printf("No good!Good-bye \n");
        break;
        default:
        printf("You are winner by %d tries\n",i+1) ;
    }
    return 0;
}