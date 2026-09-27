class Solution {
public:

    int dr[4] = {1, -1, 0, 0 };
    int dc[4]  {0, 0, -1, 1};





    void bfs(int start_row, int start_col,  vector<vector<pair<bool,bool>>>& visited, const vector<vector<int>>& heights) {
        int n = heights.size();
        int m = heights[0].size();

        queue<pair<int, int>> q; 

        visited[start_row][start_col].first = true;
        
        q.push({start_row, start_col});


        while (!q.empty()) {
            pair<int,int> curr = q.front();
            q.pop();

            for (int d = 0; d < 4; ++d) {
                int new_row = curr.first + dr[d];
                int new_col = curr.second + dc[d];

                if (new_row < 0 || new_col >= m || new_col < 0 || new_row >= n) continue;
                if (visited[new_row][new_col].first) continue;
                if (heights[new_row][new_col] < heights[curr.first][curr.second]) continue;

                visited[new_row][new_col].first = true;
                q.push({new_row, new_col});
                
            }
        }


    }

    void bfs0 (int start_row, int start_col,  vector<vector<pair<bool,bool>>>& visited, const vector<vector<int>>& heights, vector<vector <int>>& ans) {
        int n = heights.size();
        int m = heights[0].size();

        queue<pair<int,int>> qe;
        visited[start_row][start_col].second = true;
        if (visited[start_row][start_col].first) {
            ans.push_back({start_row, start_col});
        }

        qe.push({start_row, start_col});
        while (!qe.empty()) {
            pair<int,int> curr = qe.front();
            qe.pop();

            for (int d = 0; d < 4; ++d) {
                int new_row = curr.first + dr[d];
                int new_col = curr.second + dc[d];

                if (new_row < 0 || new_col >= m || new_col < 0 || new_row >= n) continue;
                if (visited[new_row][new_col].second) continue;
                if (heights[new_row][new_col] < heights[curr.first][curr.second]) continue;

                visited[new_row][new_col].second = true;

                if (visited[new_row][new_col].first) {
                     ans.push_back({new_row,new_col});

                }
                qe.push({new_row, new_col});
                

                
                
            }
        }
        

        
 







    }



    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) {
        int rows = heights.size();
        int cols = heights[0].size();

        vector<vector<pair<bool,bool>>> visited(rows, vector<pair<bool, bool>> (cols, {false, false}));
        vector<vector <int>> ans;


        for (int i = 0; i < cols; ++i) {
            if (!visited[0][i].first) {

                bfs(0,i,visited, heights);
            }
        }
        for (int i = 1; i < rows; ++i) {
            if (!visited[i][0].first) {
                bfs(i,0, visited, heights);
            }
        }

        for (int i = 0; i < cols; ++i) {
            if (!visited[rows-1][i].second) {

                bfs0(rows-1,i,visited, heights, ans);
            }
        }

        for (int i = 0; i < rows; ++i) {
            if (!visited[i][cols - 1].second) {

                bfs0(i,cols - 1,visited, heights, ans);
            }
        }

         return ans;
        

    }
};
