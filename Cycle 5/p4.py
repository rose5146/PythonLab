import palindrome


def longest_palindromic_substring(text):
    longest = ""
    n = len(text)
    for i in range(n):
        for j in range(i + 1, n + 1):
            sub = text[i:j]
            if palindrome.is_palindrome(sub) and len(sub) > len(longest):
                longest = sub
    return longest


s = input("Enter a string: ")
print("Is the whole string a palindrome?", palindrome.is_palindrome(s))
print("Longest palindromic substring:", longest_palindromic_substring(s))
