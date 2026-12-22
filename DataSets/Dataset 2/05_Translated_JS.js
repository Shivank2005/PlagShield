class SortingAssignment {
    static sort(arr, left, right) {
        // JavaScript version of the merge sort
        if (left < right) {
            let mid = Math.floor(left + (right - left) / 2);
            this.sort(arr, left, mid);
            this.sort(arr, mid + 1, right);
            this.merge(arr, left, mid, right);
        }
    }

    static merge(arr, left, mid, right) {
        let n1 = mid - left + 1;
        let n2 = right - mid;
        let L = new Array(n1);
        let R = new Array(n2);

        for (let i = 0; i < n1; i++) L[i] = arr[left + i];
        for (let j = 0; j < n2; j++) R[j] = arr[mid + 1 + j];

        let i = 0, j = 0, k = left;
        while (i < n1 && j < n2) {
            if (L[i] <= R[j]) {
                arr[k] = L[i];
                i++;
            } else {
                arr[k] = R[j];
                j++;
            }
            k++;
        }
        while (i < n1) { arr[k] = L[i]; i++; k++; }
        while (j < n2) { arr[k] = R[j]; j++; k++; }
    }
}
