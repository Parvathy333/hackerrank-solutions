if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    unique_arr = list(set(arr))
unique_arr.sort()
if len(unique_arr) >= 2:
    print(unique_arr[-2])
else:
    print("Array doesn't have a second-largest element.")
