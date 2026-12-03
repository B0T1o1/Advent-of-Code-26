# SCRATCH 3
inp = input()
def get_grid(inp):
  return inp.split("\n")
grid = get_grid(inp)
squares  = 0
COLUMNS = len(grid[0])
ROWS =  len(grid)

def check_in_grid(x,y,cols=COLUMNS,rows=ROWS):
  if 0 <= x < cols and 0 <= y < rows:
    return True
  else:
    return False


#Poor naming here and this is horrid. 
def get_square_cords(x,y,max_cols=COLUMNS,max_rows=ROWS):
  cords = []
  for i in range (1,max_cols - x):
    if y + i < ROWS:
      cords.append(((x,y),(x + i, y),(x,y+i),(x+i,y+i)))
    for col_change in range(1,i):
      row_change = i - col_change
      if check_in_grid(x + row_change, y - col_change):
        if check_in_grid(x + col_change , y + row_change):
          if check_in_grid(x + row_change + col_change, y - col_change + row_change):
            cords.append(((x,y),(x + row_change, y - col_change),(x + col_change , y + row_change),(x + row_change + col_change, y - col_change + row_change) ))
  return cords 

def is_hastag(x,y,grid):
  return grid[y][x] == "#"



def check_squares(x,y,grid):
  cords = get_square_cords(x,y)
  count = 0
  for (tl,tr,bl,br) in cords:
    if is_hastag(*tr,grid) and is_hastag(*bl,grid) and is_hastag(*br,grid):
      count += 1
  return count


for y in range(len(grid)):
  for x in range(COLUMNS):
    if grid[y][x] == "#":
      squares += check_squares(x,y,grid)
print(squares)
      
