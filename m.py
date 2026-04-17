def get_values():
    print("Multiply by N! multiply 2 numbers of your choice!")
    num1 = int(input("number 1 (this will be N): "))
    num2 = int(input("number 2: "))
    return num1, num2

def process_multiplication(n, val):

    for _ in range(1):
        result = n * val
    
    # n iterations (using the first input as n)
    print(f"Repeating result {n} times:")
    for i in range(n):
        print(f"Iteration {i+1}: {result}")
        
    return result


n, val = get_values()
final_result = process_multiplication(n, val)
print(f"Finished! Final Sum: {final_result}")
