import string

def word_frequency(file_path):
    freq = {}

    with open(file_path, 'r') as file:
        for line in file:
            # 1. Convert to lowercase
            line = line.lower()
            
            # 2. Remove punctuation
            line = line.translate(str.maketrans('', '', string.punctuation))
            
            # 3. Split into words
            words = line.split()
            
            # 4. Count frequency
            for word in words:
                freq[word] = freq.get(word, 0) + 1

    return freq


# Example usage
result = word_frequency("sample.txt")
print(result)