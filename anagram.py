# Brute - Force approach {TC : O(NlogN)} 
str1 = input()
str2 = input()

def anagram_checker(str1,str2):

    if len(str1) != len(str2):
        return False
    return sorted(str1) == sorted(str2)

print(anagram_checker(str1,str2))


# Optimal approach {TC : O(N)}

def anagram_check(str1,str2):
    if len(str1) != len(str2):
        return False

    freq = [0]*26

    for i in str1:
        freq[ord(i) - ord('A')] += 1

    for i in str2:
        freq[ord(i) - ord('A')] -= 1
    
    return all(x == 0 for x in freq)

print(anagram_check(str1,str2))


# Python approach

from collections import Counter
def checker(str1,str2):
    return Counter(str1) == Counter(str2)
print(checker(str1,str2))