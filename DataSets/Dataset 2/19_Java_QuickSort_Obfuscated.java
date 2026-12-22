public class QS_Obfuscated {
    public static void processArray(int[] data, int start, int end) {
        // Obfuscated QuickSort
        if (start < end) {
            int splitPoint = split(data, start, end);
            processArray(data, start, splitPoint - 1);
            processArray(data, splitPoint + 1, end);
        }
    }

    private static int split(int[] targetArray, int s, int e) {
        int pVal = targetArray[e];
        int idx = (s - 1);
        int counter = s;
        while(counter < e) {
            if (targetArray[counter] < pVal) {
                idx++;
                // Swap
                int t = targetArray[idx];
                targetArray[idx] = targetArray[counter];
                targetArray[counter] = t;
            }
            counter++;
        }
        int t2 = targetArray[idx + 1];
        targetArray[idx + 1] = targetArray[e];
        targetArray[e] = t2;
        return idx + 1;
    }
}
