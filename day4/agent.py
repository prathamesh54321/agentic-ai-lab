def extract_numbers(text):
    return [int(x) for x in text.split() if x.isdigit()]

def compute_average(nums):
    return sum(nums) / len(nums)

def summarize(avg):
    return f"The average is {avg}"

while True:
    q = input(">> ")

    nums = extract_numbers(q)
    print("Step 1:", nums)

    avg = compute_average(nums)
    print("Step 2:", avg)

    print("Step 3:", summarize(avg))
