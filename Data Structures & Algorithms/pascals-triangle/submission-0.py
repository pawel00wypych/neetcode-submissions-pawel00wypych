class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        p_triangle = [[1]]

        for i in range(numRows-1):
            row = [1]
            if i > 0:
                for j in range(len(p_triangle[i])-1):
                    row.append(p_triangle[i][j]+p_triangle[i][j+1])
            row.append(1)
            p_triangle.append(row)
        return p_triangle