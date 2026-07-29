# Check if two strings are anagrams of each other
s="anagram"
t="nagaram"
for i in range(len(s)):
    if s[i] not in t:
        print("False")
        break
else:
        print("True")