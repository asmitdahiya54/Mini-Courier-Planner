def merge_sort(parcels):
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2
    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]["priority"] >= right[j]["priority"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]


def merge_sort_trace(parcels):
    events = []

    def sort(items):
        if len(items) <= 1:
            return items

        mid = len(items) // 2
        events.append({
            "stage": "Divide",
            "items": [p["id"] for p in items]
        })

        left = sort(items[:mid])
        right = sort(items[mid:])

        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i]["priority"] >= right[j]["priority"]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        events.append({
            "stage": "Merge",
            "items": [p["id"] for p in result]
        })

        return result

    result = sort(parcels)

    return result, events
