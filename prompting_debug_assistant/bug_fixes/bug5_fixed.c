#include <stdio.h>
#include <string.h>

int main(void)
{
    char greeting[] = "Hello";
    char name[] = "World";
    int a = 5;
    int b = 2;
    float result = (float)a / b;

    printf("%s %s\n", greeting, name);
    printf("Division result: %.2f\n", result);
    return (0);
}
