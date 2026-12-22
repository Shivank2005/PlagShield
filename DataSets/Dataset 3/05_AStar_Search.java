import java.util.*;
public class AStar {
    public void findPath(int[][] graph, int[] heuristic, int source, int target) {
        int V = graph.length;
        int[] gScore = new int[V];
        int[] fScore = new int[V];
        boolean[] visited = new boolean[V];
        
        Arrays.fill(gScore, Integer.MAX_VALUE);
        Arrays.fill(fScore, Integer.MAX_VALUE);
        gScore[source] = 0;
        fScore[source] = heuristic[source];
        
        for (int i = 0; i < V; i++) {
            int u = getLowestFScore(fScore, visited);
            if (u == target) break;
            
            visited[u] = true;
            for (int v = 0; v < V; v++) {
                if (!visited[v] && graph[u][v] != 0) {
                    int tentativeG = gScore[u] + graph[u][v];
                    if (tentativeG < gScore[v]) {
                        gScore[v] = tentativeG;
                        fScore[v] = gScore[v] + heuristic[v];
                    }
                }
            }
        }
    }
    
    private int getLowestFScore(int[] fScore, boolean[] visited) {
        int min = Integer.MAX_VALUE, minIndex = -1;
        for (int v = 0; v < fScore.length; v++) {
            if (!visited[v] && fScore[v] <= min) {
                min = fScore[v];
                minIndex = v;
            }
        }
        return minIndex;
    }
}