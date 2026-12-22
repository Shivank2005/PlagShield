class SortingAssignment {
    static func sort(arr: inout [Int], left: Int, right: Int) {
        if left < right {
            let mid = left + (right - left) / 2
            sort(arr: &arr, left: left, right: mid)
            sort(arr: &arr, left: mid + 1, right: right)
            merge(arr: &arr, left: left, mid: mid, right: right)
        }
    }

    static func merge(arr: inout [Int], left: Int, mid: Int, right: Int) {
        let n1 = mid - left + 1
        let n2 = right - mid
        
        var L = [Int](repeating: 0, count: n1)
        var R = [Int](repeating: 0, count: n2)

        for i in 0..<n1 { L[i] = arr[left + i] }
        for j in 0..<n2 { R[j] = arr[mid + 1 + j] }

        var i = 0, j = 0, k = left
        while i < n1 && j < n2 {
            if L[i] <= R[j] {
                arr[k] = L[i]
                i += 1
            } else {
                arr[k] = R[j]
                j += 1
            }
            k += 1
        }
        while i < n1 { arr[k] = L[i]; i += 1; k += 1 }
        while j < n2 { arr[k] = R[j]; j += 1; k += 1 }
    }
}
