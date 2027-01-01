#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>

int main() 
{
 char ch;
    char s[20], sen[100];
    scanf("%c", &ch);
    scanf("%s", s);
    scanf("\n");
    scanf("%[^\n]%*c", sen);
    printf("%c\n", ch);
    printf("%s\n", s);
    printf("%s\n", sen);
//printf("%c", ch);
    /* Enter your code here. Read input from STDIN. Print output to STDOUT */    
    //printf("H");
    //printf("\nHello.");
    //printf("\nHow are you?");
    return 0;
}
