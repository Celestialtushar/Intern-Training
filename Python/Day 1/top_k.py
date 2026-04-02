def top_k_frequent(nums, k):
    # Step 1: Count frequency
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    # Step 2: Create buckets
    buckets = [[] for _ in range(len(nums) + 1)]

    # Step 3: Fill buckets
    for num, count in freq.items():
        buckets[count].append(num)

    # Step 4: Get top k elements
    result = []
    for i in range(len(buckets) - 1, -1, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result
    
    nums = [1,1,1,2,2,3] 
    k = 2 
    x = top_k_frequent(nums, k)
    print("frequency of top k elements:", x)