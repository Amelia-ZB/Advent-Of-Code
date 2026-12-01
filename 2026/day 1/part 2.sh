#!/bin/bash

sort input.txt | uniq -c | sort -n | head -n 3 | sed -E 's/^ *[0-9]+ //g' | tr '\n' '*' | {
    read -r expr;
    expr=${expr::-1}
    # echo "$expr"
    echo $(( expr ));
    }