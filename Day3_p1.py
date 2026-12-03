# SCRATCH 3
inp = input()
def get_grid(inp):
  return inp.split("\n")
grid = get_grid(inp)
squares  = 0
COLUMNS = len(grid[0])
ROWS =  len(grid)



def get_square_cords(x,y,max_cols=COLUMNS,max_rows=ROWS):
  cords = []
  for i in range (1,max_cols - x):
    if y + i < ROWS:
      cords.append(((x,y),(x + i, y),(x,y+i),(x+i,y+i)))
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
      
