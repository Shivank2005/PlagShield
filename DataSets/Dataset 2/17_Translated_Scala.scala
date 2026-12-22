object SortingAssignment {
  def sort(arr: Array[Int], left: Int, right: Int): Unit = {
    if (left < right) {
      val mid = left + (right - left) / 2
      sort(arr, left, mid)
      sort(arr, mid + 1, right)
      merge(arr, left, mid, right)
    }
  }

  private def merge(arr: Array[Int], left: Int, mid: Int, right: Int): Unit = {
    val n1 = mid - left + 1
    val n2 = right - mid
    val L = new Array[Int](n1)
    val R = new Array[Int](n2)

    for (i <- 0 until n1) L(i) = arr(left + i)
    for (j <- 0 until n2) R(j) = arr(mid + 1 + j)

    var i = 0
    var j = 0
    var k = left

    while (i < n1 && j < n2) {
      if (L(i) <= R(j)) {
        arr(k) = L(i)
        i += 1
      } else {
        arr(k) = R(j)
        j += 1
      }
      k += 1
    }

    while (i < n1) { arr(k) = L(i); i += 1; k += 1 }
    while (j < n2) { arr(k) = R(j); j += 1; k += 1 }
  }
}
