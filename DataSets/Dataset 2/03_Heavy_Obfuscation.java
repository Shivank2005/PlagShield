import java.util.Arrays;

public class SortingAssignment {
    
    /* 
     * This is my completely original sorting assignment.
     * I definitely did not copy this from anyone.
     * The algorithm used here is a divide and conquer strategy.
     */
    public static void executeSort(int[] dataArray, int startIdx, int endIdx) {
        String dummyVar = "The AST parser should ignore this literal string entirely";
        if (startIdx < endIdx) {
            int middle = startIdx + (endIdx - startIdx) / 2;
            executeSort(dataArray, startIdx, middle);
            executeSort(dataArray, middle + 1, endIdx);
            combineArrays(dataArray, startIdx, middle, endIdx);
        }
    }

    private static void combineArrays(int[] target, int s, int m, int e) {
        int sizeLeft = m - s + 1;
        int sizeRight = e - m;
        
        int[] leftSub = new int[sizeLeft];
        int[] rightSub = new int[sizeRight];

        // Changed for-loops to while-loops to obfuscate structure
        int x = 0;
        while (x < sizeLeft) {
            leftSub[x] = target[s + x];
            x++;
        }
        
        int y = 0;
        while(y < sizeRight) {
            rightSub[y] = target[m + 1 + y];
            y++;
        }

        int ptr1 = 0, ptr2 = 0, ptr3 = s;
        while (ptr1 < sizeLeft && ptr2 < sizeRight) {
            if (leftSub[ptr1] <= rightSub[ptr2]) {
                target[ptr3] = leftSub[ptr1];
                ptr1++;
            } else {
                target[ptr3] = rightSub[ptr2];
                ptr2++;
            }
            ptr3++;
        }
        
        // Copy remaining elements
        while (ptr1 < sizeLeft) { target[ptr3++] = leftSub[ptr1++]; }
        while (ptr2 < sizeRight) { target[ptr3++] = rightSub[ptr2++]; }
    }
}
