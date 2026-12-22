class SortingAssignment
  def self.sort(arr, left, right)
    if left < right
      mid = left + (right - left) / 2
      sort(arr, left, mid)
      sort(arr, mid + 1, right)
      merge(arr, left, mid, right)
    end
  end

  def self.merge(arr, left, mid, right)
    n1 = mid - left + 1
    n2 = right - mid

    left_arr = Array.new(n1)
    right_arr = Array.new(n2)

    (0...n1).each { |i| left_arr[i] = arr[left + i] }
    (0...n2).each { |j| right_arr[j] = arr[mid + 1 + j] }

    i = 0
    j = 0
    k = left

    while i < n1 && j < n2
      if left_arr[i] <= right_arr[j]
        arr[k] = left_arr[i]
        i += 1
      else
        arr[k] = right_arr[j]
        j += 1
      end
      k += 1
    end

    while i < n1
      arr[k] = left_arr[i]
      i += 1
      k += 1
    end

    while j < n2
      arr[k] = right_arr[j]
      j += 1
      k += 1
    end
  end
end
