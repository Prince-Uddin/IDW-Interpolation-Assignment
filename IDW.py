import math  # Import math module
grid = [[1.0, None, 3.0], # Input grid with missing values
        [None, None, 2.0],
        [4.0, 5.0, None]]
def idw(grid):  # Define IDW function
    rows = len(grid)  # Number of rows
    columns = len(grid[0]) # Number of columns
    new_grid = [] # Create a new grid
    for row in grid :
        new_grid.append(row.copy())
    
    for i in range (rows):
        for j in range (columns):
            if grid [i][j] is None: # Identify missing cells
                total_weight = 0
                total_weighted_value = 0
                for x in range ( rows):
                    for y in range (columns):
                        if grid [x][y] is not None: # Identify known cells
                            distance = math.sqrt ((i-x)**2+(j-y)**2) # Calculate Euclidean distance
                            weight = 1 / distance**2  # Calculate inverse distance weight
                            value = grid [x][y]
                            weighted_value = weight*value # Calculate weighted value
                            total_weight += weight
                            total_weighted_value += weighted_value
                interpolated_value = total_weighted_value / total_weight # Calculate interpolated value
                new_grid [i][j] = interpolated_value # Fill the missing cell
    return new_grid # Return the completed grid
result = idw (grid) # Call the IDW function
for row in result:
     print(row)

