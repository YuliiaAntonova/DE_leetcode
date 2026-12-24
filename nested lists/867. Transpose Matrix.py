class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        class Solution:
            def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
                if not matrix:
                    return []

                rows_count = len(matrix)
                columns_count = len(matrix[0])


                new_matrix = []

                for j in range(columns_count):
                    tmp = []

                    for i in range(rows_count):
                        tmp.append(matrix[i][j])

                    new_matrix.append(tmp)

                return new_matrix



matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix[0])
# Output: [[1,4,7],[2,5,8],[3,6,9]]
res = Solution().transpose(matrix)
print(res)