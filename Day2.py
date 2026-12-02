# SCRATCH 2
inp = input()

def difference (start,finish) -> int:

  value = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}
  pos0 = value[start]
  pos1 = value[finish]
  if pos1 > pos0:
    return pos1 - pos0
  else:
    return 6 + pos1 - pos0
    
def calc_dist (inp):
  out = 0
  last = "r"
  for col in inp:
    out += difference(last,col)
    last = col
  return out

def find_max(start, possible):
  max_c = ""
  max_n = 0
  for c in possible:
    dist = difference(start,c)
    if dist > max_n:
      max_c = c
      max_n = dist
  return max_c

def counts(inp):
  cs = {}
  for c in inp:
    cs[c] = cs.get(c,0) + 1 
  return cs

def sort(inp):
  last = "r"
  couns = counts(inp)
  possible = set(inp)
  new_string = ""
  for i in range(len(possible)):
    next_c = find_max(last, possible)
    possible.remove(next_c)
    new_string += next_c * couns[next_c]
  return new_string

    
print(calc_dist(sort(inp)))
  
  