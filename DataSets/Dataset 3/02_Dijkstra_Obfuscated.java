import java.util.*;
public class NetworkRouter {
    // Computes routing paths
    public void calculateRoutes(int[][] matrix, int startNode) {
        int totalNodes = matrix.length;
        int[] costs = new int[totalNodes];
        boolean[] processed = new boolean[totalNodes];
        
        for(int x=0; x<totalNodes; x++) { costs[x] = 999999999; }
        costs[startNode] = 0;
        
        int counter = 0;
        while(counter < totalNodes - 1) {
            int currentNode = getLowestCostNode(costs, processed);
            processed[currentNode] = true;
            
            int neighbor = 0;
            while(neighbor < totalNodes) {
                boolean isValid = !processed[neighbor] && matrix[currentNode][neighbor] > 0;
                if (isValid) {
                    int newCost = costs[currentNode] + matrix[currentNode][neighbor];
                    if (newCost < costs[neighbor]) {
                        costs[neighbor] = newCost;
                    }
                }
                neighbor++;
            }
            counter++;
        }
    }
    
    private int getLowestCostNode(int[] c, boolean[] p) {
        int lowest = 999999999;
        int target = -1;
        for (int i = 0; i < c.length; i++) {
            if (p[i] == false) {
                if (c[i] <= lowest) {
                    lowest = c[i];
                    target = i;
                }
            }
        }
        return target;
    }
}