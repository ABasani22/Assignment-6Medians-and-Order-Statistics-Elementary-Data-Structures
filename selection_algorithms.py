
import random

# ---------------- Randomized Quickselect ----------------
def randomized_partition(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    pivot = arr[high]

    i = low
    for j in range(low, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    arr[i], arr[high] = arr[high], arr[i]
    return i

def randomized_quickselect(arr, low, high, k):
    if low == high:
        return arr[low]

    pivot_index = randomized_partition(arr, low, high)
    order = pivot_index - low + 1

    if order == k:
        return arr[pivot_index]
    elif k < order:
        return randomized_quickselect(arr, low, pivot_index - 1, k)
    else:
        return randomized_quickselect(arr, pivot_index + 1, high, k - order)


# ---------------- Deterministic Median of Medians ----------------
def select(arr, k):
    if len(arr) <= 5:
        return sorted(arr)[k]

    groups = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = [sorted(group)[len(group)//2] for group in groups]

    pivot = select(medians, len(medians)//2)

    lows = [x for x in arr if x < pivot]
    highs = [x for x in arr if x > pivot]
    pivots = [x for x in arr if x == pivot]

    if k < len(lows):
        return select(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return select(highs, k - len(lows) - len(pivots))


if __name__ == "__main__":
    data = [12,3,5,7,4,19,26,10,21,8]
    k = 4

    print("Randomized Quickselect:", randomized_quickselect(data.copy(),0,len(data)-1,k))
    print("Deterministic Median of Medians:", select(data.copy(),k))
