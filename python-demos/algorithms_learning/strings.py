def longest_unique_substring(s: str) -> str:
    """ Find the longest substring without repeating characters.  """
    last_seen = {}
    left_start = 0
    left = 0
    max_length = 0
    for right, chr in enumerate(s):
        if last_seen.get(chr, -1) >= left:
            left = last_seen[chr] + 1
        
        last_seen[chr] = right
        if right - left + 1 > max_length:
            left_start = left
            max_length = right - left + 1
    print(f"left_start: {left_start}, max_length: {max_length}")
    return s[left_start: left_start + max_length]

if __name__ == "__main__":
    test_string = "abcabcbb"
    result = longest_unique_substring(test_string)
    print(f"The longest substring without repeating characters in '{test_string}' is: '{result}'")  
    