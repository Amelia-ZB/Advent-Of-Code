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

// assumes it has all the letters
int main (void) {
    FILE *f = fopen("input.txt", "r");

    int counts = 0;

    int c;
    while ((c = fgetc(f)) != EOF) {
        counts++;
    }

    int r = (counts - 5) * 6 + 5*5;

    printf("%d\n", r);
}