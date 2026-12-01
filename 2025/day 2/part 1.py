from math import log10

INPUT = [i.split("-") for i in "9226466333-9226692707,55432-96230,4151-6365,686836-836582,519296-634281,355894-471980,971626-1037744,25107-44804,15139904-15163735,155452-255998,2093-4136,829776608-829880425,4444385616-4444502989,2208288-2231858,261-399,66-119,91876508-91956018,2828255673-2828317078,312330-341840,6464-10967,5489467-5621638,1-18,426-834,3434321102-3434378477,4865070-4972019,54475091-54592515,147-257,48664376-48836792,45-61,1183-1877,24-43".split(",")]
#INPUT = [i.split("-") for i in "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124".split(",")]

#INPUT = [["9226466333", "9226692707"]]
#

print(INPUT)
# find range for first half

def round_up(x: str) -> str:
    if len(x) % 2 == 0:
        # even number of digits
        return x
    return "1" + "0" * len(x)

def round_down(x: str) -> str:
    if len(x) % 2 == 0:
        # even number of digits
        return x
    return "9" * (len(x)-1)

def half(x: str) -> int:
    if len(x) % 2 == 1:
        # odd number of digits
        raise Exception
    
    l = len(x) // 2
    return int(x[:l])

def other_half(x: str) -> int:
    if len(x) % 2 == 1:
        # odd number of digits
        raise Exception
    
    l = len(x) // 2
    return int(x[l:])

half_input = [[half(round_up(i[0])), half(round_down(i[1]))] for i in INPUT]
second_half_input = [(other_half(round_up(i[0])), other_half(round_down(i[1]))) for i in INPUT]

for i in range(len(INPUT)):
    if second_half_input[i][0] <= half_input[i][0]:
        # invalid ID in the first half-value half
        pass
    else:
        half_input[i][0] += 1
        
    if second_half_input[i][1] >= half_input[i][1]:
        # invalid ID in last half-value
        pass
    else:
        half_input[i][1] -= 1
        
half_input = [i for i in half_input if i[0] <= i[1]]

print(half_input)

total = 0

# (a, a+n)

# a|a + (a+1)|(a+1) + (a+2)|(a+2) + ... + (a+n)|(a+n) = 
# ½(a+n)(a+n+1) - ½(a-1)(a) | ...
# ½((a+n)(a+n+1) - a(a-1)) | ...

for i, j in half_input:
    a, n = i, j-i
    order = int(log10(i) + 1) #       * left + right halves
    t = (1/2) * ((a+n)*(a+n+1) - a*(a-1)) * (10**order + 1)
    
    total += t

print(total)