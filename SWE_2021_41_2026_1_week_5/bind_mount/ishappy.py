def isHappy(n):
  temp = str(n)
  next = int(0)
  thisset = set()

  while True:
    for i in temp:
      m=int(i)
      next = next+(m*m)
    if(next==1):
      return True
    else:
      temp = str(next)
      next = int(0)

    if temp in thisset:
      return False
    else :
      thisset.add(temp)
      
      
if __name__=="__main__":
    sample0_output=isHappy(19)
    sample1_output=isHappy(2)
    
    with open("/app/bind_mount/output.txt", "w") as f:
        f.write(f"19: {sample0_output}\n")
        f.write(f"2: {sample1_output}\n")
        print("Results saved to /app/bind_mount/output.txt")