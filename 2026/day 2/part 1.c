#include <stdio.h>

int chartoint (char c) {
    switch (c) {
    case 'r': return 0;
    case 'o': return 1;
    case 'y': return 2;
    case 'g': return 3;
    case 'b': return 4;
    case 'v': return 5;
    }
    printf("errrorrrrr\n");
    return -1;
}

int distance (int curr, int target) {
    if (curr == target) return 6;
    if (curr < target) return target - curr;
    return 6 - curr + target;
}

int main (void) {
    FILE *f = fopen("input.txt", "r");

    int current = 0;
    int d = 0;

    int c;
    while ((c = fgetc(f)) != EOF) {
        d += distance(current, chartoint(c));
        current = chartoint(c);
    }

    printf("%d\n", d);
}
