#include <stdio.h>
#include <string.h>

int main(void)
{
    char greeting[5] = "Hello";
    char name[] = "World";
    int a = 5;
    int b = 2;
    float result = a / b;

    printf("%s %s\n", greeting, name);
    printf("Division result: %.2f\n", result);
    return (0);
}
