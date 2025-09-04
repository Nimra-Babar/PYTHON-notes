# num=int(input("enter a num  "))
# for i in range(2,num):
#   if (num%i==0):
#     print("number is not prime")
#     break
#   else:
#     print("number is  prime")


# num=int(input("enter a num  "))
# i=0
# sum=0
# while(i<num):
#     sum+=i
#     i+=1
# print(sum)

# def rev(n):
#     return(n[::-1])

# print(rev("hello"))


def count_vowels(s):
    vowels = "aeiouAEIOU"
    return sum(s.count(vowel) for vowel in vowels)

print(count_vowels("hello"))  # Output: 2


# def countvowels(n):
#     vowel="aeiouAEIOU"
#     return sum(n.count(vowel) for vo in vowel)

# print(countvowels("hello"))

   