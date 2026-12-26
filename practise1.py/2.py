    # nums = [1,5,4,2,9,9,9]
# k = 3

# left = 0
# freq = {}
# summ = 0
# best = 0

# for right in range(len(nums)):
#     freq[nums[right]] = freq.get(nums[right], 0) + 1
#     summ += nums[right]

#     if right - left + 1 == k:

#         if len(freq) == k:
#             best = max(best, summ)

#         summ -= nums[left]

#         freq[nums[left]] -= 1

#         if freq[nums[left]] == 0:
#             del freq[nums[left]]

#         left += 1

# print(best)




# nums = [1,1,1,0,0,0,1,1,1,1,0]
# k = 2
# zeros=0
# best=0
# left=0
# for right in range(len(nums)):
#     if nums[right]==0:
#         zeros+=1
#     while zeros>k:
#         if nums[left]==1:
#             left+=1
#         else:
#             zeros-=1
#             left+=1
#     best=max(best,right-left+1)    
# print(best)            
            
            
            
            
# s = "abcdabcdebb"
# left=0
# freq={}
# best=0
# for right in range(len(s)):
#     freq[s[right]] = freq.get(s[right], 0) + 1
#     while freq[s[right]]>1:
#         freq[s[left]]-=1
#         if freq[s[left]] == 0:
#             del freq[s[left]]
#         left+=1    
            
#     best=max(best,right-left+1)
        
# print(best)                




# nums = [23,2,4,6,7]
# k = 13
# freq={0:-1} 
# pre=0
# for i in range(len(nums)):
#     pre+=nums[i]
#     rem=pre%k
#     if rem in freq:
#         if i-freq[rem]>=2:
#             print(True)
#             break
#     else:
#         freq[rem] = i
        
        
    
    
    
    
######################recursion#################################################recursion#################################################recursion#################################################recursion###########################

# def fun(count):
#     if count==3:
#         return
#     print("Adii")
#     count+=1
#     fun(count)
# fun(count=0)  



# def fun(i,n):
#     if i==6:
#         return
#     print(i)
#     fun(i+1,n)
# fun(i=1,n=6)  


# def fun(i,n):
#     if i<n:
#         return
#     print(i)
#     fun(i-1,n)
# fun(10,1)      
    
    
# def fun(n):
#     if n==1:
#         return 1
#     return n*fun(n-1)    

# print((fun(5)))


# def fun(n):
#     if n==1:
#         return 1
#     return n+fun(n-1)
# print(fun(10))
    
# i=0
# j=0  
# def fun(i,j,arr):

#     if i>=j:
#         return True
#     if arr[i]==arr[j]:
#         i+=1
#         j-=1
#     else:
#         return False
#     return fun(i,j,arr)
# print(fun(i=0,j=4,arr="madam") )   


# def fun(x,n):
#     if n==1:
#         return x
#     return x*fun(x,n-1)
# print(fun(2,5))




# def fun(n):
#     if n==0:
#         return 1
#     if n==1:
#         return 1
#     return fun(n-1)+fun(n-2)
# print(fun(5))

# def fun(n,m):
#     if n==1 or m==1:
#         return 1
#     return fun(n,m-1)+fun(n-1,m)
# print(fun(3,3))


# def fun(i,arr):
#     if i >= len(arr):
#         return 0
#     rob=arr[i]+fun(i+2,arr)
#     skip=fun(i+1,arr)
#     return max(rob,skip)
# print(fun(0,[2,7,9,3,1]))



# def fun(i,arr):
#     if i>=len(arr):
#         return 0
#     rob=arr[i]+fun(i+2,arr)
# #     skip=arr[i+1]
# #     return max(rob,skip)
# # print(fun(i=0,arr=[3,2,7,10]))

# ###########################backtracking#####################################################################
# "How many choices do I have at each recursive step?"

# If the answer is:

# 2 choices → Think Take/Skip.
# Many choices → Think Loop.



# def backtrack(index):

#     if index == len(nums):
#         ans.append(path[:])
#         return

#     # Take
#     path.append(nums[index])
#     backtrack(index+1)

#     # Undo
#     path.pop()

#     # Skip
#     backtrack(index+1)


# nums = [1,2,3]

# ans = []
# path = []

# backtrack(0)

# print(ans)         


# def backtrack(index):

#     if index == len(nums):  
#         ans.append(path[:])
#         return

#     # Take
#     if path[-1]!=path[:]:
#         path.append(nums[index])
#     backtrack(index+1)

#     # Undo
#     path.pop()

#     # Skip
#     backtrack(index+1)


# nums = [1,2,2]

# ans = []
# path = []

# backtrack(0)

# print(ans)  







# nums=[1,2,3]
# def backtrack(index):

#     if index == len(nums):  
#         ans.append(path[:])
#         return
#     for index in range(len(nums)):
    
#         path.append(nums[index])
#     backtrack(index+1)
    
#     path.pop()
#     backtrack(index+1)
# # nums = [1,2,2]

# ans = []
# path = []

# backtrack(0)

# print(ans)  

    
# ans = []
# path = []
# used = [False, False, False]    
# nums=[1,2,3]
# def backtrack(index):
#     if len(path)==len(nums):
#         ans.append(path[:])
#         return
#     for i in range(len(nums)):
#         if not used[i]:
#             used[i]=True
#             path.append(nums[i])
#             backtrack(index+1) 
#             path.pop()
#             used[i]=False
# backtrack(0)    
# print(ans)

# 1. Backtracking is about making choices

# Before today, you were trying to think:

# "How do I generate all answers?"

# Now you think:

# "What choices do I have from the current state?"

# For this problem, the choices are:

# (
# )
# 2. Not every choice is valid

# This is the first problem where you had to prune.

# Before exploring a branch, ask:

# Can I place "(" ?

# Can I place ")" ?

# If not, don't recurse.

# This is a huge backtracking concept.

# 3. State matters

# You discovered that recursion needs information about the current state.

# Here the state is:

# path
# open
# close

# Without this information, the recursive call cannot continue correctly.

# 4. Choose → Explore → Undo

# You finally wrote the classic pattern:

# path.append(...)

# backtrack(...)

# path.pop()

# This is the heart of backtracking.

# 5. The template became real

# Earlier you asked about this template:

# Base case

# Choices

# Check validity

# Choose

# Recurse

# Undo

# Today you actually filled it.

# Template	Generate Parentheses
# Base case	len(path)==2*n
# Choices	( and )
# Invalid	open==n or close>=open
# Choose	path.append()
# Recurse	backtrack(...)
# Undo	path.pop()

# This is probably the biggest thing you learned.

# 6. Not every backtracking problem needs a loop

# This is something new.

# Earlier:

# Permutations:

# for choice in choices:

# Today:

# if can_place_open:
#     ...

# if can_place_close:
#     ...

# There are still two choices, but they don't have to come from a loop.

# 7. Different problems need different state

# Compare everything you've learned so far:

# Subsets

# State:

# index
# path
# Permutations

# State:

# path
# used
# Generate Parentheses

# State:

# path
# open
# close

# This is a really important realization:

# Every backtracking problem asks, "What information do I need to describe my current state?"

# Once you know the state, the recursion becomes much easier to write.
# ans = []
# path = []
# open=0
# close=0
# def backtrack(n,open,close):
#     if len(path)==n*2:
#         ans.append(path[:])
#         return
   
#     for i in ["(",")"]:

#             if i=="(" and open<n:
#                 path.append("(")
#                 backtrack(n,open+1,close)
#                 path.pop()
         
#             if i==")":
#                 if close<n:
#                     if close<open:
#                             path.append(")") 
#                             backtrack(n,open,close+1)
#                             path.pop()
# backtrack(2,0,0)      
# print(ans)                        

                                    

        
        
# ans = []
# path = []

# def backtrack(tar, nums, summ, start):
#     if summ == tar:
#         ans.append(path[:])
#         return

#     for i in range(start, len(nums)):
#         if summ + nums[i] <= tar:

#             path.append(nums[i])

#             backtrack(tar, nums, summ + nums[i], i)

#             path.pop()

# backtrack(7, [2,3,6,7], 0, 0)
# print(ans) 
# 1. State is everything ⭐⭐⭐⭐⭐

# Before coding, ask:

# What information does the next recursive call need?

# For this problem, the state is:

# start
# remaining target (or sum)
# path

# Every backtracking problem has a different state.

# 2. The start parameter

# This is the biggest lesson.

# start means:

# "The next recursive call is only allowed to choose from this index onward."

# It serves two purposes:

# ✅ Allows reusing the current element.
# ✅ Prevents duplicate combinations like:
# 2 3
# 3 2
# 3. Think in terms of choices

# Every recursive call asks:

# "What can I choose next?"

# Not:

# "What is the whole answer?"

# That mindset shift is huge.

# 4. Choose → Recurse → Undo

# Every backtracking problem follows:

# Choose

# Recurse

# Undo

# You finally got comfortable with this pattern.

# 5. Don't plan ahead

# This was your biggest confusion.

# You kept asking:

# "How many times should I choose 2?"

# Now you know:

# The algorithm never knows.

# It simply keeps exploring until it succeeds or fails.

# 6. Parent and child calls have different state

# This is subtle but important.

# Parent:

# path = [2]

# Child:

# path = [2,2]

# Each recursive call has its own view of the problem.

# 7. Parameters describe the current world

# This is a mental model I want you to keep forever.

# Instead of thinking:

# "Parameters are inputs."

# Think:

# "Parameters describe the world that this recursive call lives in."

# For example:

# backtrack(start=1, target=4)

# means:

# "I'm in a world where I have 4 left to make, and I'm only allowed to choose from index 1 onward."

# That way of reading recursive calls makes them much easier to understand.

# 8. You don't modify everything

# Instead of doing:

# summ += nums[i]
# ...
# summ -= nums[i]

# you learned it's often cleaner to pass the updated value directly:

# backtrack(..., summ + nums[i], ...)

# This keeps the parent's state untouched.

# 9. The same template, different state

# Look at your journey:

# Problem	State
# Subsets	index, path
# Permutations	used, path
# Generate Parentheses	open, close, path
# Combination Sum	start, remaining target, path

# Notice something?

# The template never changed.

# Only the state changed.

# ⭐ The biggest lesson of all

# If there's one thing I hope you take away, it's this:

# Backtracking isn't about writing recursion. It's about identifying the right state.         

# s = "aab"
# path=[]
# ans=[]
# end=0
# def ispalin(s):
#     return s==s[::-1]
        
# def backtrack(start):
#     if start == len(s):
#         ans.append(path[:])
#         return
#     for end in range(start,len(s)):
#         piece=s[start:end+1]
#         if ispalin(piece):
#             path.append(piece)
#             backtrack(end+1)
#             path.pop()

 
# backtrack(0)
# print(ans  )   


 
# path=[]
# ans=[]
# s="25525511135"
# def backtrack(start):
#     if start == len(s):
#         if len(path) == 4:
#             ans.append(path[:])
#             return
#     for end in range(start, min(start+3,len(s))):
#         peace = s[start:end + 1]
#         if int(peace)<=255:
#             continue
        
            
#         path.append(peace)
#         backtrack(end+3)
#         path.pop()
# backtrack(0)
# print(ans)            
            
        
      


# path = []
# ans = []

# def backtrack(start, s, k):
#     if start == len(s):
#         return

#     first = s[start]

#     for i in range(len(k)):
#         path.append(first)
#         path.append(k[i])

#         ans.append("".join(path))

#         path.pop()
#         path.pop()

#     backtrack(start + 1, s, k)

# backtrack(0, "abc", "def")
# print(ans)
      
      
      
# ans=[]
# path=[]
# k=0
# def backtrack(start,target,nums,summ):
#     global k
#     nums.sort()
#     if summ==target:
#         ans.append(path[:])
#         return
#     for i in range(start,len(nums)):
#         if summ+nums[i]>target:
#             continue
#         if nums[i]!=k:
#             path.append(nums[i])
#             backtrack(i+1,target,nums,summ+nums[i])
#             k=path.pop()
# backtrack(0,4,[1,1,2,2],0)            
# print(ans)


# ans=[]
# path=[]
# def backtrack(start,nums,k,summ):
#     nums.sort()
#     cond=sum(nums)//k
#     if summ==cond:
#         ans.append(path[:])
#         return
#     for i in range(start,len(nums)):
#         if summ+nums[i]<=cond:
#             path.append(nums[i])
#             backtrack(i+1,nums,k,summ+nums[i])
#         if path:            
#             path.pop()
#             summ-=nums[i]
# backtrack(0,[1,1,2,2,3,3],3,0)
# print(ans      
            
            
#trees########################################################   ############################   ############################   ############################   ############################   ############################   ############################   ############################   ############################               


# from collections import deque
# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(1)

# root.left = Node(2)
# root.right = Node(3)

# root.left.left = Node(4)
# root.left.right = Node(5)

# root.right.left = Node(6)
# root.right.right = Node(7)

# root.left.left.left = Node(8)
# root.left.left.right = Node(9)

# root.right.left.right = Node(10)

# queue = deque([root])
# ans = []
# used=True
# while queue:

#     level = []

#     size = len(queue)

#     for _ in range(size):

#         node = queue.popleft()

#         level.append(node.val)
            
#         if node.left:
#                 queue.append(node.left)

#         if node.right:
#                 queue.append(node.right)

                
#     if used:    
#         ans.append(level)
#         used=False
#     else:
#         level.reverse()
#         ans.append(level)
#         used=True   

# print(ans)



# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(1)

# root.left = Node(2)
# root.right = Node(2)

# root.left.left = Node(3)
# root.left.right = Node(4)

# root.right.left = Node(4)
# root.right.right = Node(3)
# def sameTree(root1, root2):

#     # 1)
#     if root1 is None and root2 is None:
#         return True

#     # 2)
#     if root1 is None or root2 is None:
#         return False

#     # 3)
#     if root1.val != root2.val:
#         return False

#     # 4)
#     left = sameTree(root1.left, root2.right)

#     # 5)
#     right = sameTree(root1.right, root2.left)

#     # 6)
#     if left == True and right == True:
#         return True

#     # 7)
#     return False
# def sym(root):
#     return sameTree(root.left,root.right)

# print(sym(root))





# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(4)

# root.left = Node(2)
# root.right = Node(7)

# root.left.left = Node(1)
# root.left.right = Node(3)

# root.right.left = Node(6)
# root.right.right = Node(9)
# def sameTree(root1):
#     if root1 is None:
#         return 

#     root1.left, root1.right = root1.right, root1.left
    
#     sameTree(root1.left)

#     sameTree(root1.right)



from collections import deque
# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(3)

# root.left = Node(9)
# root.right = Node(20)

# root.right.left = Node(15)
# root.right.right = Node(7)
# queue = deque([root])
# ans = []
# used=True
# summ=0
# while queue:

#     level = []
#     size = len(queue)

#     for _ in range(size):

#         node = queue.popleft()

#         level.append(node.val)
#         if node.left:
#                 queue.append(node.left)

#         if node.right:
#                 queue.append(node.right)
#     for i in range(len(level)):
#         summ+=level[i]
#     total=summ/len(level)
#     ans.append(total)
#     summ=0
# print(ans)     



# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(1)

# root.left = Node(2)
# root.right = Node(3)

# root.left.left = Node(4)
# root.right.right = Node(5)

# x = 4
# y = 5       
# from collections import deque

# queue = deque([root])

# while queue:

#     level = []
#     size = len(queue)

#     for _ in range(size):

#         node = queue.popleft()

#         level.append(node.val)

#         if node.left and node.right:

#             if node.left.val == x and node.right.val == y:
#                 print(False)
#                 exit()

#             if node.left.val == y and node.right.val == x:
#                 print(False)
#                 exit()

#         if node.left:
#             queue.append(node.left)

#         if node.right:
#             queue.append(node.right)

#     if x in level and y in level:
#         print(True)
#         break

#     if (x in level) != (y in level):
#         print(False)
#         break



# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(10)

# root.left = Node(5)
# root.right = Node(15)

# root.left.left = Node(3)
# root.left.right = Node(7)

# root.right.left = Node(12)
# root.right.right = Node(18)

# root.left.right.left = Node(6)

# root.right.left.right = Node(13)

# root.right.right.left = Node(17)
# queue = deque([root])
# ans = []
# while queue:

#     level = []

#     size = len(queue)

#     for _ in range(size):

#         node = queue.popleft()

#         level.append(node.val)
            
#         if node.left:
#                 queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
#     ans.append(level[-1])                
# print(ans)                



# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None
#         self.next = None


# root = Node(1)

# root.left = Node(2)
# root.right = Node(3)

# root.left.left = Node(4)
# root.left.right = Node(5)

# root.right.left = Node(6)
# root.right.right = Node(7)
# queue = deque([root])
# ans = []
# ans1=[]
# while queue:

#     level = []

#     size = len(queue)

#     for _ in range(size):

#         node = queue.popleft()

#         level.append(node.val)
#         if node.left:
#                 queue.append(node.left)
#                 ans.append(node.left.val)
#                 if node.right:
#                     root.left.next = root.right
#                     ans.append(root.left.next.val)
#                 else:
#                     ans.append("#")
#         if node.right:
#             queue.append(node.right)
    

# print(ans)



# nums = [1,5,4,2,9,9,9]
# k = 3

# left=0
# summ=0
# best=0
# freq={}

# for right in range(len(nums)):
#     summ+=nums[right]
#     freq[nums[right]] = freq.get(nums[right], 0) + 1
#     while right-left+1>k:
#         summ-=nums[left]
#         if freq[nums[right]]>1:
#                 freq[nums[left]] -= 1

#         if freq[nums[left]] == 0:
#             del freq[nums[left]]

#         left += 1
        
#     best=max(best,summ)
# print(best)    


# target = 7
# nums = [2,3,1,2,4,7]
# left=0
# summ=0
# best = float('inf')
# for right in range(len(nums)):
#     summ+=nums[right]
#     while summ>=target:
#         best=min(best,right-left+1)
#         summ-=nums[left]
#         left+=1
# print(best)
# nums=[1,1,1]
# curr=0
# freq={0:1}
# count=0
# k=2
# for i in range(len(nums)):
#     curr+=nums[i]
#     now=curr-k
#     if now in freq:
#         count+=freq[now]
#     freq[curr]=freq.get(curr,0)+1
# print(count)    
# print(freq)

# nums = [1, -1, 5, -2, 3]
# k = 3

# summ = 0
# best = 0
# freq = {0: -1}

# for i in range(len(nums)):
#     summ += nums[i]
#     now = summ - k

#     if now in freq:
#         best = max(best, i - freq[now])

#     if summ not in freq:
#         freq[summ] = i

# print(best)   


# nums = [4,5,0,-2,-3,1]
# k = 5
# pre=0
# freq={0:1}
# best=0
# count=0
# for i in range(len(nums)):
#     pre+=nums[i]
#     rem=pre%k
#     if rem in freq:
#         count+=freq[rem]
#     freq[rem]=freq.get(rem,0)+1    
# print(count)    



# nums = [23,2,4,6,7]
# k = 6
# pre=0
# freq={0:1}
# best=0
# count=0
# for i in range(len(nums)):
#     pre+=nums[i]
#     rem=pre%k
#     if rem in freq:
#         if i-freq[rem]>=2:
#             print(True)
#             break
#     freq[rem]=i   



# nums = [6,7,8,1,2,3,4,5]
# target = 8
# nums = [6,7,8,1,2,3,4,5]
# target = 3
# left=0
# right=len(nums)-1
# while left<=right:
#     mid=left+(right-left)//2
    
#     if nums[mid] == target:
#         print(mid)
#         break

#     elif nums[mid]<nums[right]:
#         if nums[mid]<target<=nums[right]:
#             left=mid+1
#         else:
#             right=mid-1

    
#     elif nums[left]>nums[mid]:
#         if nums[left]<=target<nums[mid]:
#             right=mid-1
#         else:
#             left=mid+1



# nums = [1,2]
# left=0
# right=len(nums)-1
# while left<right:
#     mid=left+(right-left)//2
  
#     if nums[mid-1]<nums[mid]>nums[mid+1]:
#         print(mid)
#         break
#     if nums[mid]<nums[mid+1]:
#         left=mid+1
#     else:
#         right=mid
        
        
# nums=[1,1,1,2,2,3,3]
# i=0
# j=i+1
# while j<len(nums):
#     if nums[i]==nums[j]:
#         j+=1
#     else:
#         nums[i+1],nums[j]=nums[j],nums[i+1]
#         i+=1
#         j+=1
# print(nums)
    
# a = [-1, 0, 1, 2, -1, -4]
# a.sort()
# i=0
# result=[]
# n=len(a)
# for i in range(n - 2):

#     if i > 0 and a[i] == a[i - 1]:
#         continue

#     left = i + 1
#     right = n - 1
#     sum = -1 * a[i]

#     while left < right:
#         s = a[left] + a[right]

#         if s == sum:
#             result.append([a[i], a[left], a[right]])

#             left += 1
#             right -= 1

#             while left < n and a[left] == a[left - 1]:
#                 left += 1

#             while right > 0 and a[right] == a[right + 1]:
#                 right -= 1

#         elif s < sum:
#             left += 1
#         else:
#             right -= 1
# print(result)
# print(a)

  
  
    
# a = [-1, 0, 1, 2, -1, -4]
# a.sort()
# i=0
# result=[]
# n=len(a)
# for i in range(n - 2):
#     if i>0 and a[i]==a[i-1]:
#         continue
#     left=i+1
#     right=n-1
#     sum=-1*a[i]
    
#     while left<right:
#         s=a[left]+a[right ]
#         if s==sum:
#             result.append([a[i],a[left],a[right ]])
#             left+=1
#             right-=1
#             while (left<n and a[left ]==a[left - 1]):
#                 left+=1
#             while (right>0 and a[right ]==a[right - 1]):
            
#                 right+=1                      
#         elif s<sum:
#             left+=1
#         else:
#             right-=1  
# print(result)            



    
# a = [-1, 0, 1, 2, -1, -4]
# a.sort()
# i=0
# result=[]
# n=len(a)
# for i in range(n - 2):

#     if i > 0 and a[i] == a[i - 1]:
#         continue

#     left = i + 1
#     right = n - 1
#     sum = -1 * a[i]

#     while left < right:
#         s = a[left] + a[right]

#         if s == sum:
#             result.append([a[i], a[left], a[right]])

#             left += 1
#             right -= 1

#             while left < n and a[left] == a[left - 1]:
#                 left += 1

#             while right > 0 and a[right] == a[right + 1]:
#                 right -= 1

#         elif s < sum:
#             left += 1
#         else:
#             right -= 1
# print(result)
# print(a)


# class Solution:
#     def threeSumClosest(self, nums: List[int], target: int) -> int:
#         nums.sort()

#         result_sum = nums[0] + nums[1] + nums[2]
#         max_diff = abs(result_sum - target)

#         for i in range(len(nums) - 2):

#             left = i + 1
#             right = len(nums) - 1

#             while left < right:

#                 sum = nums[i] + nums[left] + nums[right]

#                 diff = abs(sum - target)

#                 if diff < max_diff:
#                     max_diff = diff
#                     result_sum = sum

#                 if sum < target:
#                     left += 1

#                 elif sum > target:
#                     right -= 1

#                 else:
#                     return sum

#         return result_sum
    

# a = [-4, -1, 2, 5]
# target = 3
# a.sort()
# i=0
# n=len(a)
# res=a[0]+a[1]+a[2]
# max_diff=abs(target-res)
# for i in range(n - 2):
#     left = i + 1
#     right = n - 1
    

#     while left < right:
#         s = a[i]+a[left] + a[right]    
#         diff=abs(target-s)
#         if diff<max_diff:
#             max_diff=diff
#             res=s
            
#         if s<target:
#             left+=1
#         else:
#             right-=1
# print(res)
        


# a = [-3, -1, 0, 2, 4]
# target = 2
# count=0
# n=len(a)

    
# for i in range(n-2):
#     left=i+1
#     right=n-1
    
#     while left<right:
#         sum=a[i]+a[left]+a[right]
#         print(a[i],a[left],a[right])
#         if sum<target:
#             count+=right-left
#             left+=1


#         else:
#             right-=1
        
# print(count)
# # [-3, -1, 4] → 0 < 2
# # [-3,  0,  2] → -1 < 2
# # [-3,  0,  4] → 1 < 2
# # [-1,  0,  2] → 1 < 2



# a = [1, 2, 3, 4, 5, 7, 8]
# limit = 5
# n=len(a)
# count=0
# for i in range(n-2):
#     left=i+1
#     right=n-1
    
#     while left < right:
#         if a[right]-a[left]<limit:
#             print(a[i],a[left],a[right])
#             count+=right-left
#             left+=1
#         else:
#             right-=1
# print(count)            
        
        
        
# ##########BACKTRACKING REVISION####################################################################################################################################################   
# nums = [1, 2, 3]
# res=[]
# path=[]
# def backtrack(nums,start):
#     res.append(path[:])
#     for i in range(start,len(nums)):
#         path.append(nums[i])
#         backtrack(nums,i+1)
#         path.pop()
# backtrack([1,2,3],0)
# print(res)        
# nums = [1, 2, 3]

# res = []
# path = []
  


    



# nums = [1, 2, 3, 4]
# k = 2
# path=[]
# res=[]
# def backtrack(nums,start):
#     if len(path)==2:
#         res.append(path[:])
#         return
        
    
#     for i in range(start,len(nums)):
#         path.append(nums[i])
#         backtrack(nums,i+1)
#         path.pop()
# backtrack(nums,0)
# print(res)          

# s="aab"

# path=[]
# res=[]
# def backtrack(nums,start):
#     if start == len(s):
#         res.append(path[:])
#         return
#     for end in range(start,len(nums)):
#         part=s[start:end+1]
#         if part==part[::-1]:
            
#             path.append(part)
#             backtrack(nums,end+1)
#             path.pop()
# backtrack(s,0)   
# print(res)     


# nums=[1,2,3]
# res=[]
# path=[]
# used = [False] * len(nums)
# def backtrack(nums):
#     if len(path)==len(nums):
#         res.append(path[:])
#         return
#     for i in range(len(nums)):
#         if not used[i]:
            
#             path.append(nums[i])
#             used[i]=True
#             backtrack(nums)
#             path.pop()
#             used[i]=False
# backtrack(nums)
# print(res)
        
        
# nums=[0,1,2,0,1,2]
# i=0
# mid=0
# j=len(nums)-1
# while mid<=j:
#     if nums[mid]==1:
#         mid+=1
#     elif nums[mid]==0:
#         nums[mid],nums[i]=nums[i],nums[mid]
#         mid+=1
#         i+=1
#     else:
#         nums[mid],nums[j]=nums[j],nums[mid]
#         j-=1
# print(nums)          


#trees###########################################################################################################################################################
# from collections import deque

# from collections import deque

# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# # Create tree
# root = Node(3)

# root.left = Node(9)
# root.right = Node(20)

# root.right.left = Node(15)
# root.right.right = Node(7)


# # Level Order Traversal
# queue = deque([root])
# res=[]
# while queue:
#     level=[]
    
#     for _ in range(len(queue)):
#         node=queue.popleft()
#         level.append(node.val)
        
#         if node.left:
#             queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
#     res.append(level)
# print(res)



# from collections import deque

# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# # Create tree
# root = Node(3)

# root.left = Node(9)
# root.right = Node(20)

# root.right.left = Node(15)
# root.right.right = Node(7)


# # Level Order Traversal
# queue = deque([root])
# res=[]
# while queue:
#     level=[]
    
#     for _ in range(len(queue)):
#         node=queue.popleft()
#         level.append(node.val)
        
#         if node.left:
#             queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
#     a=sum(level)/len(level)
#     res.append(a)
# print(res)

from collections import deque

# from collections import deque

# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None
#         self.next = None


# root = Node(1)

# root.left = Node(2)
# root.right = Node(3)

# root.left.left = Node(4)
# root.left.right = Node(5)

# root.right.left = Node(6)
# root.right.right = Node(7)



# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None
#         self.next = None
# queue=deque([root])

# while queue :
#     level=[]
#     prev=None
#     for i in range(len(queue)):
#         node = queue.popleft()
#         if prev:
#             prev.next=Node
#         prev=Node
        
#         if node.left:
#             queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
            
            
            
            
        
# from collections import deque

# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# # Create tree
# root = Node(3)

# root.left = Node(9)
# root.right = Node(20)

# root.right.left = Node(15)
# root.right.right = Node(7)


# # Level Order Traversal
# queue = deque([root])
# res=[]
# while queue:
#     level=[]
    
#     for _ in range(len(queue)):
#         node=queue.popleft()
#         level.append(node.val)
        
#         if node.left:
#             queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
#     res.append(level)
# res.reverse()
# print(res)    




# from collections import deque

# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# # Create tree
# root = Node(10)

# root.left = Node(6)
# root.right = Node(15)

# root.left.left = Node(2)
# root.left.right = Node(8)

# root.right.right = Node(20)


# # Level Order Traversal
# queue = deque([root])
# res=[]
# best=0
# while queue:
#     level=[]
    
#     for _ in range(len(queue)):
#         node=queue.popleft()
        
        
#         if node.left:
#             queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
            
#         best=max(best,node.val)
#     res.append(best)    
#     best=0
        
# print(res)    


# from collections import deque

# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(1)

# root.left = Node(2)
# root.right = Node(3)

# root.left.right = Node(5)
# root.right.right = Node(4)

# # Level Order Traversal
# queue = deque([root])
# res=[root.val]
# best=0
# while queue:
#     level=[]
    
#     for i in range(len(queue)):
#         node=queue.popleft()

#         if node.left:
#             queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
#         if i==len(queue)-1:
#             res.append(node.val)


# print(res)    



# from collections import deque

# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None


# root = Node(1)

# root.left = Node(2)
# root.right = Node(3)

# root.left.right = Node(5)
# root.right.right = Node(4)

# # Level Order Traversal
# queue = deque([root])
# res=[root.val]
# best=0
# while queue:
#     level=[]
    
#     for i in range(len(queue)):
#         node=queue.popleft()

#         if node.left:
#             queue.append(node.left)
#         if node.right:
#             queue.append(node.right)
#         if i==len(queue)-1:
#             res.append(node.val)
# print(res)    
#######################stack###################################################################################################################################stack############################################################################################################

# nums = [2, 1, 5, 3, 4]
# stack=[]
# res=[-1]*len(nums)
# for i in range(len(nums)):
#     while stack and nums[i]>nums[stack[-1]]:
#         j=stack.pop()
#         res[j]=nums[i]
        
#     stack.append(i)
# print(res)



# nums = [2, 1, 5, 3, 4]
# stack=[]
# res=[-1]*len(nums)
# for i in range(len(nums)):
#     while stack and nums[i]>nums[stack[-1]]:
#         j=stack.pop()
#         res[j] =nums[i]

#     stack.append(i)
# print(res)


# nums = [73, 74, 75, 71, 69, 72, 76, 73]
# stack=[]
# res=[0]*len(nums)

# for i in range(len(nums)):
#     while stack and nums[i]>nums[stack[-1]]:
#         res[stack[-1]]=i-stack[-1]
#         stack.pop()
#     stack.append(i)
# print(res)    
        
        
# nums = [1,2,3,4,5]
# stack=[]
# res=[1]*len(nums)
# for i in range(len (nums)):
#     while stack and nums[i]>=nums[stack[-1]]:
#         stack.pop()
#     if stack:
#         res[i]=(i-stack[-1])
#     else:
#         res[i] = i + 1        
#     stack.append(i)
# print(res)
        
        
        



# nums = [10,5,-6]
# stack=[]
# res=[]
# for i in range(len (nums)):   
#     alive=True
#     if nums[i]<0:

#         while stack and stack[-1]>0:
#             if stack[-1]<abs(nums[i]):
#                 stack.pop()
#             elif abs(nums[i]) == stack[-1]:
#                 stack.pop()
#                 alive = False
#                 break
                
#             else:
#                 alive=False
#                 break
#         if alive:
#             stack.append(nums[i])
#     else:
        
#         stack.append(nums[i])    
# print(stack)


# nums = [100, 80, 60, 70, 60, 75, 85]
# stack=[]
# res=[1]*len(nums)
# for i in range(len(nums)):
#     while stack and nums[i]>=nums[stack[-1]]:
#         stack.pop()
#     if stack:
#             res[i]=(i-stack[-1])
#     else:
#             res[i]=i+1
#     stack.append(i)
# print(res)        


# s = "deeedbbcccbdaa"
# k = 3
# stack=[]
# count=1
# for i in range(len(s)):
#     if stack and stack[-1] ==s[i]:
#         count+=1

#     if count==3:
#         while stack and count!=0:
#             stack.pop()
#             count-=1
#     stack.append(s[i])
        
# print(stack)        

# s = "deeedbbcccbdaa"
# k = 3

# stack = []

# for ch in s:
#     if stack and stack[-1][0] == ch:
#         stack[-1] = (ch, stack[-1][1] + 1)
#     else:
#         stack.append((ch, 1))

#     if stack[-1][1] == k:
#         stack.pop()

# result = ""

# for ch, count in stack:
#     result += ch * count

# print(result)


# nums = "10200"
# stack = []
# k = 1

# 1. Track exactly how many deletions you are allowed to make
# count = k 

# for i in range(len(nums)):
#     while stack and nums[i] < stack[-1] and count > 0:
#         stack.pop()
#         count -= 1
        
#     stack.append(nums[i])

# 2. If the string was already in increasing order, drop the largest remaining digits
# if count > 0:
#     stack = stack[:-count]

# 3. Join the list, remove leading zeros, and handle the empty string edge case
# print(stack)



# num = "123456"
# k = 3
# stack=[]
# count=3
# for i in range(len(num)):
#     while stack and (stack[-1])>(num[i]) and count>0:

#             stack.pop()
#             count-=1
#     stack.append(num[i])          
# while count>0:
#     stack.pop()
#     count-=1


# print("".join(stack))       

# nums="23123"
# sta=[]
# for i in range(len(nums)):
#     while sta and sta[-1]>nums[i]:
#         sta.pop()
#     sta.append(nums[i])
# print(sta)

# heights = [4, 2, 3, 2, 4]
# stack = []
# res = [0] * len(heights)

# for i in range(len(heights)-1):
#     while stack and heights[i]<stack[-1]:
#         stack.pop()
#         res[i]+=1
#     if stack:
#         res[i]+=1
#     stack.append(heights[i])
# print(res)



# nums = [1,1,1,1,1,2,2,2,2,3,4]
# i=0
# for j in range(1,len(nums)):
#     if nums[j]!=nums[i]:
#         i+=1
        
#         nums[i],nums[j]=nums[j],nums[i]
    

# print(nums)
    
    
    
# nums = [2,0,1,2,2,3,0,4,2]
# val = 0
# i=0
# for j in range(len(nums)):
#     if nums[j]!=val:
#         nums[i],nums[j]=nums[j],nums[i]
#         i+=1
# print(nums)
            

# nums=[1,1,1,2,2,2,3,3,3]
# i=1
# count=1
# for j in range(1,len(nums)):
#     if nums[j]!=nums[j-1]:
#         count=1
#     else:
#         count+=1

        
#     if count<=2:
#         nums[i]=nums[j]
#         i+=1
# print(nums)


# nums = ["a","b","b","b","c"]
# i=0
# count=1
# for j in range(1,len(nums)):
#     if nums[j]!=nums[j-1]:
#         nums[i]=nums[j-1]
#         nums[i+1]=str(count)
#         i+=1
#         count=1
#         i+=1
#     else:
#         count+=1
# if i+1<len(nums):
    
#     nums[i+1]=str(count)
# print(nums)

# nums=[1,0,2,0,3]
# i=len(nums)-1
# for j in range(len(nums) - 1, -1, -1):
    
#     if nums[j]==0:
#         nums[i]=nums[j+1]
        
#         nums[j+1]=0
#         i=j

# print(nums)     


# source = [1, 0, 2, 3]
# N = 4
# destination = [0] * (2 * N)
# s = 0
# d = 0

# for s in range(N):
#     if source[s] == 0:
#         destination[d] = 0
#         d += 1
#         destination[d] = 0
#     else:
#         destination[d] = source[s]

#     d += 1
    
    

# print(destination[:d-1])


# source = [1, 0, 2, 3]
# N = 4
# destination = [0] * (2 * N)
# s = 0
# d=0
# for s in range(N):
#     if source[s]!=0:
#         destination[d]=source[s]
#     else:
#         destination[d]=0
#         d+=1
#         destination[d]=0
#     d+=1
# print(destination)
        
        
        
# nums=[1,2,3,4]
# i=0

# for j in range(len(nums)):
#     if nums[j]%2==0:
#         if j%2==0:
#             i+=1
#         else:
#             if i<len(nums):
#                 nums[i+1],nums[j]=nums[j],nums[i+1]
#                 i+=1
#     if nums[j]%2!=0:
#         if j%2==0:
            
#             continue
            
#         else:
#             i+=1
# print(nums)


# nums=[1,2,3,4]
# i=0
# j=1
# while i<len(nums) or j<len(nums)-1:
#     while  nums[i]%2==0 and i<len(nums):
#         i+=2
#     while nums[j]%2!=0 and j<len(nums)-1:
#         j+=2
#     if i<len(nums) and j<len(nums):
#         nums[i],nums[j]=nums[j],nums[i]
# print(nums)

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# def searchBST(root, target):

#     while root:

#         if root.val == target:
#             return root

#         elif target < root.val:
#             root = root.left

#         else:
#             root = root.right

#     return None


# # Create BST
# root = TreeNode(4)
# root.left = TreeNode(2)
# root.right = TreeNode(7)

# root.left.left = TreeNode(1)
# root.left.right = TreeNode(3)


# # Search
# target = 2

# result = searchBST(root, target)


# # Print result
# if result:
#     print("Found:", result.val)
# else:
#     print("Not Found")
################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################################

    
# class TreeNode: 
#     def __init__(self, val=0, left=None, right=None): 
#         self.val = val 
#         self.left = left 
#         self.right = right 
 
 
# def insertBST(root, val):
#     if root is None:
#         return TreeNode(val)

#     original = root

#     while True:
#         if val < root.val:
#             if root.left is None:
#                 root.left = TreeNode(val)
#                 break
#             root = root.left

#         else:
#             if root.right is None:
#                 root.right = TreeNode(val)
#                 break
#             root = root.right

#     return original
# # Create BST 
# root = TreeNode(4) 
# root.left = TreeNode(2) 
# root.right = TreeNode(7) 
 
# root.left.left = TreeNode(1) 
# root.left.right = TreeNode(3) 
 
 
# # Search 
# val = 5
# root = insertBST(root, val)


# # Print inorder to check the insertion
# def inorder(root):
#     if root is None:
#         return

#     inorder(root.left)
#     print(root.val, end=" ")
#     inorder(root.right)


# inorder(root)


    
# class TreeNode: 
#     def __init__(self, val=0, left=None, right=None): 
#         self.val = val 
#         self.left = left 
#         self.right = right 
 
# def insertBST(root, val):
#     if root is None:
#         return TreeNode(val)
#     org=root
#     count=0
#     while True:
#         if root.val>val:
#             if root.left is None:
#                 root.left=TreeNode(val)
#                 break
#             root=root.left
#             count+=1
#         else:

#             if root.right is None:
#                 root.right=TreeNode(val)
#                 break
#             root=root.right
#             count+=1
            
#     return count
            
            
    
    
    
# root = TreeNode(10)
# root.left = TreeNode(5)
# root.right = TreeNode(15)

# root.left.left = TreeNode(3)
# root.left.right = TreeNode(7)

# root.right.left = TreeNode(12)
# root.right.right = TreeNode(20)

# val = 6
# count = insertBST(root, val)
# print(count)



    
# class TreeNode: 
#     def __init__(self, val=0, left=None, right=None): 
#         self.val = val 
#         self.left = left 
#         self.right = right 
 
# def find(root):

#     while True:
#         if root.right is None:
#             print(root.val)
#             break
#         else:
#             root=root.right

# root = TreeNode(10)
# root.left = TreeNode(5)
# root.right = TreeNode(15)
# root.left.left = TreeNode(3)
# root.left.right = TreeNode(7)
# root.right.left = TreeNode(12)
# root.right.right = TreeNode(20)
# find(root)





# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# def find(root,low,high):
#     if root is None:
#         return True
#     if root.val<=low or root.val>=high:
#         return False
#     left_re=find(root.left,low,root.val)
#     rig_re=find(root.right,root.val,high)
#     if left_re==False or rig_re==False:
#         return False
#     return True




# root = TreeNode(5)
# root.left = TreeNode(2)
# root.right = TreeNode(7)
# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)
# root.right.left = TreeNode(6)
# root.right.right = TreeNode(8)

# print(find(root, float("-inf"), float("inf")))



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# def find(root, high, low):
#     if root is None:
#         return None

#     if root.val <= low or root.val >= high:
#         return root.val

#     rig = find(root.left, root.val, low)
#     lef = find(root.right, high, root.val)

#     if rig is not None:
#         return rig

#     if lef is not None:
#         return lef

#     return None


# root = TreeNode(8)
# root.left = TreeNode(3)
# root.right = TreeNode(10)
# root.left.left = TreeNode(1)
# root.left.right = TreeNode(6)
# root.left.right.left = TreeNode(4)
# root.left.right.right = TreeNode(12)
# root.right.right = TreeNode(14)

# print(find(root, float("inf"), float("-inf")))



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root):
#     while root:
#             if p.val < root.val and q.val < root.val:
#                 root = root.left
#             elif p.val > root.val and q.val > root.val:
#                 root = root.right
#             else:
#                 return root
#     return None
# root = TreeNode(10)

# root.left = TreeNode(5)
# root.right = TreeNode(15)

# root.left.left = TreeNode(2)
# root.left.right = TreeNode(7)

# root.right.left = TreeNode(12)
# root.right.right = TreeNode(20)

# root.left.right.left = TreeNode(6)
# root.left.right.right = TreeNode(8)

# p = root.left.right.left     # 6
# q = root.left.right.right    # 8

# print(find(root))





# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root):
#     while root:
#         if root.val==val:
#             return root.val
#         elif root.val<val:
#             root=root.right
#         else:
#             root=root.left


# root = TreeNode(8)

# root.left = TreeNode(3)
# root.right = TreeNode(10)

# root.left.left = TreeNode(1)
# root.left.right = TreeNode(6)

# root.left.right.left = TreeNode(4)
# root.left.right.right = TreeNode(7)

# val = 6

# print(find(root))




# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root,best):
#     while root:
#         if root.val==key:
#             return root.val
#         elif root.val>key:
#             best=min(best,root.val)
#             root=root.left
#         else:
#             root=root.right
#     return best
# root = TreeNode(15)

# root.left = TreeNode(10)
# root.right = TreeNode(20)

# root.left.left = TreeNode(5)
# root.left.right = TreeNode(12)

# root.right.left = TreeNode(18)
# root.right.right = TreeNode(25)

# key = 17
# print(find(root,float('inf')))



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root,best):
#     while root:
#         if root.val==key:
#             return root.val
#         elif root.val>key:
#             root=root.left
#         else:
#             best=max(best,root.val)
#             root=root.right
#     return best
# root = TreeNode(15)

# root.left = TreeNode(10)
# root.right = TreeNode(20)

# root.left.left = TreeNode(5)
# root.left.right = TreeNode(12)

# root.right.left = TreeNode(18)
# root.right.right = TreeNode(25)

# key = 17
# print(find(root,float('-inf')))



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root,val):
#     org=root
#     while root:
#         if root.val >val:
#             if root.left is None:
#                 root.left = TreeNode(val)
#                 break
#             else:
#                 root = root.left
                
#         elif root.val<val:
#             if root.right is None:
#                 root.right=TreeNode(val)
#                 break
#             else:
#                 root = root.right
  
#     return root
# root = TreeNode(8)

# root.left = TreeNode(3)
# root.right = TreeNode(10)

# root.left.left = TreeNode(1)
# root.left.right = TreeNode(6)

# root.left.right.left = TreeNode(4)
# root.left.right.right = TreeNode(7)

# val = 5
# result = find(root, val)

# if result is not None:
#     print("Inserted")
# else:
#     print("Not inserted")
    


# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# res=[]
# def inorder(root):
#     if root is None:
#         return
#     inorder(root.left)
#     res.append(root.val)
#     inorder(root.right)
    
    
                

  
# root = TreeNode(5)

# root.left = TreeNode(3)
# root.right = TreeNode(7)

# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)

# root.right.right = TreeNode(8)
# k=3
# inorder(root)

# print(res[k-1])
    
    


# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# count=0
        
# def inorder(root):
#     global count

#     if root is None:
#         return

#     inorder(root.left)

#     count += 1

#     if count == k:
#         print(root.val)
#         return

#     inorder(root.right)
    
                

  
# root = TreeNode(5)

# root.left = TreeNode(3)
# root.right = TreeNode(7)

# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)

# root.right.right = TreeNode(8)
# k=3
# inorder(root)

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
        
# def find(root,high,low):
#     if root is None:
#         return
#     if root.val >= high or root.val <= low:
#         return False
#     lef=find(root.left,root.val,low)
#     rig=find(root.right,high,root.val)
#     if lef==False or rig ==False:
#         return False
#     return True
    
    
# root = TreeNode(8)

# root.left = TreeNode(1)
# root.right = TreeNode(10)

# root.left.left = TreeNode(1)
# root.left.right = TreeNode(6)

# root.left.right.left = TreeNode(4)
# root.left.right.right = TreeNode(7)

# root.right.right = TreeNode(14)
# root.right.right.left = TreeNode(13)

# print(find(root,float('inf'),float('-inf')))



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
        
# def find(root):

#     if root.val>p and root.val>q:
#         return find(root.left)
#     elif root.val<p and root.val<q:
#         return find(root.right)
        
#     else:
#         return root
    
# root = TreeNode(6)

# root.left = TreeNode(2)
# root.right = TreeNode(8)

# root.left.left = TreeNode(0)
# root.left.right = TreeNode(4)

# root.left.right.left = TreeNode(3)
# root.left.right.right = TreeNode(5)

# root.right.left = TreeNode(7)
# root.right.right = TreeNode(9)

# p = 12
# q = 17    # 5

# print(find(root).val)


# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
        
# def find(root):
#     if root is None:
#         return
#     find(root.left)
#     if root.val==p.val:
#         if root.right:
            
#             root=root.right
#             print(root.val)
#             return
#         else:
#             print("NONe")
#             return
#     find(root.right)
    


    
# root = TreeNode(20)

# root.left = TreeNode(10)
# root.right = TreeNode(30)

# root.left.left = TreeNode(5)
# root.left.right = TreeNode(15)

# root.left.right.left = TreeNode(12)
# root.left.right.right = TreeNode(17)

# p = root.left.right.right 

# find(root)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
# def find(root):
#     if root is None:
#         return
#     succ=None
#     if root.val<p.val:
#         find(root.right)
#         succ=root.val
#     else:
#         find(root.left)
        
    


    
# root = TreeNode(20)

# root.left = TreeNode(10)
# root.right = TreeNode(30)

# root.left.left = TreeNode(5)
# root.left.right = TreeNode(15)

# root.left.right.left = TreeNode(12)
# root.left.right.right = TreeNode(17)

# p = root.left.right.right 

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# succ = None

# def find(root):
#     global succ

#     while root:
#         if root.val>p.val:
#             succ=root
#             root=root.left
#         else:
#             root=root.right
#     return succ
        


    
# root = TreeNode(20)

# root.left = TreeNode(10)
# root.right = TreeNode(30)

# root.left.left = TreeNode(5)
# root.left.right = TreeNode(15)

# root.left.right.left = TreeNode(12)
# root.left.right.right = TreeNode(17)

# p = root.left.right
# result = find(root)

# if result:
#     print(result.val)
# else:
#     print(None)


# class BSTIterator:

#     def __init__(self, root):
#         self.root = root
#     def inorder(self,root):
#         if root is None:
#             return
#         self.inorder(root.left)
#         self.inorder(root.right)
        
#     def next(self):
#         if self.root is None:
#             return
#         if BSTIterator.next():
#             inorder
        
        
        
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# succ = []

# def find(root):
#     if root is None:
#         return
#     find(root.left)
#     succ.append(root.val)
#     find(root.right)
#     return None
# root = TreeNode(10)

# root.left = TreeNode(5)
# root.right = TreeNode(15)

# root.left.left = TreeNode(3)
# root.left.right = TreeNode(7)

# root.right.left = TreeNode(12)
# root.right.right = TreeNode(20)

# k = 25
# find(root)
# i=0
# j=len(succ)-1
# while i<j:
#     if succ[i]+succ[j]==k:
#         print("True")
#         break
#     elif succ[i]+succ[j]<k:
#         i+=1
#     else:
#         j-=1
        
        
        
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# succ = []
# prev = None
# count = 0
# first = None
# mid = None
# last = None

# def find(root):
#     global prev, first, mid, last, count

#     if root is None:
#         return

#     find(root.left)

#     if prev is not None and prev.val > root.val:
#         if count == 0:
#             first = prev
#             mid = root
#             count += 1
#         if count == 1:
#             last = root

#     prev = root

#     find(root.right)

# root = TreeNode(3)
# root.left = TreeNode(1)
# root.right = TreeNode(4)
# root.right.left = TreeNode(2)

# find(root)

# if first and last:
#     first.val, last.val = last.val, first.val
# elif first and mid:
#     first.val, mid.val = mid.val, first.val          


    
        
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# succ = []
# prev = None
# count = 0
# first = None
# mid = None
# last = None

# def find(root):
#     global prev, first, mid, last

#     if root is None:
#         return

#     find(root.left)

#     if prev is not None and prev.val > root.val:
#         if count==0:
#             first=prev
#             mid=root
#             count+=1
#         if count==1:
#             last=root

#     prev = root

#     find(root.right)


# root = TreeNode(3)
# root.left = TreeNode(1)
# root.right = TreeNode(4)
# root.right.left = TreeNode(2)

# find(root)

# if first and last:
#     first.val, last.val = last.val, first.val
# elif first and mid:
#     first.val, mid.val = mid.val, first.val          


                
                
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# count=0
# def find(root):
#     global count

#     if root is None:
   
        
#         return

#     find(root.right)
#     if root:
#         count+=root.val
#         root.val = count       
#     find(root.left)
#     if root:
#         count+=root.val
#         root.val = count    
# root = TreeNode(2)
# root.left = TreeNode(1)
# root.right = TreeNode(3)

# find(root)

#         5
#        / \
#       3   7
#      / \ / \
#     2  4 6  8
    
    
#         26
#        /  \
#      33    15
#      / \   / \
#    35  30 21  8     
# def show_tree(root, space=0, indent=4):
#     if root is None:
#         return

#     show_tree(root.right, space + indent, indent)

#     if space:
#         print(" " * space, end="")
#     print(root.val)

#     show_tree(root.left, space + indent, indent) 
# show_tree(root)    




# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# lis1=[]
# lis2=[]
# def find(root,arr):
    
#     if root is None:
#         return
#     find(root.left,arr)
#     arr.append(root.val)
#     find(root.right,arr)





       
# root1 = TreeNode(2)
# root1.left = TreeNode(1)

# root2 = TreeNode(3)
# root2.left = TreeNode(0)
# root2.right = TreeNode(4)
# find(root1,lis1)

# find(root2,lis2)
# i=0
# j=0
# res=[]
# while i<len(lis1) and j<len(lis2):
#     if lis1[i]<lis2[j]:
#         res.append(lis1[i])
#         i+=1
#     else:
#         res.append(lis2[j])
#         j+=1
# res.extend(lis1[i:])
# res.extend(lis2[j:])
        
# print(res)

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# arr = []

# def find(root):
#     if root is None:
#         return

#     find(root.left)
#     arr.append(root.val)
#     find(root.right)


# root = TreeNode(10)
# root.left = TreeNode(5)
# root.right = TreeNode(15)
# root.left.left = TreeNode(3)
# root.left.left.left = TreeNode(1)
# root.right.right = TreeNode(20)

# find(root)
# print(arr)


# def fun(l, r, arr):
#     if l > r:
#         return None

#     mid = (l + r) // 2
#     root = TreeNode(arr[mid])

#     root.left = fun(l, mid - 1, arr)
#     root.right = fun(mid + 1, r, arr)

#     return root


# root = fun(0, len(arr) - 1, arr)


# def show_tree(root, level=0):
#     if root is None:
#         return

#     show_tree(root.right, level + 1)
#     print("    " * level + str(root.val))
#     show_tree(root.left, level + 1)


# show_tree(root)



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# arr = []

# def find(root):
#     if root is None:
#         return

#     find(root.left)
#     arr.append(root.val)
#     find(root.right)


# root = TreeNode(10)
# root.left = TreeNode(5)
# root.right = TreeNode(15)
# root.left.left = TreeNode(3)
# root.left.left.left = TreeNode(1)
# root.right.right = TreeNode(20)

# find(root)
# nums = [-10, -3, 0, 5, 9]

# def fun(l,r,nums):
#     if l>r: 
#         return None
#     mid=(r+l)//2
#     root=TreeNode(nums[mid])
#     root.left=fun(l,mid-1,nums)
#     root.right=fun(mid+1,r,nums)
#     return root
# root = fun(0, len(nums) - 1, nums)






# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# arr = []

# def find(root):
#     if root is None:
#         return

#     find(root.left)
#     arr.append(root.val)
#     find(root.right)


# root = TreeNode(5)
# root.left = TreeNode(3)
# root.right = TreeNode(6)

# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)
# root.left.left.left = TreeNode(1)

# root.right.right = TreeNode(8)
# root.right.right.left = TreeNode(7)
# root.right.right.right = TreeNode(9)

# find(root)

# new_root = TreeNode(arr[0])
# curr = new_root

# for i in range(1, len(arr)):
#     curr.right = TreeNode(arr[i])
#     curr = curr.right


# def display(root):
#     if root is None:
#         return

#     print(root.val, end="")
#     if root.right:
#         print(" -> ", end="")
#     display(root.right)


# display(new_root)



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right




# def find(root):
#     while root:
#         if root.val==val:
#             return root
#         if root.val>val:
#             root=root.left
#         else:
#             root=root.right
        
#     return root


# root = TreeNode(4)
# root.left = TreeNode(2)
# root.right = TreeNode(7)
# root.left.left = TreeNode(1)
# root.left.right = TreeNode(3)

# val= 2

# result = find(root)
# print(result.val if result else None)


# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# def find(root):
#     if root is None:
#         return TreeNode(val)

#     org = root
#     prev = None

#     while root:
#         prev = root

#         if root.val > val:
#             root = root.left
#         else:
#             root = root.right

#     if prev.val > val:
#         prev.left = TreeNode(val)
#     else:
#         prev.right = TreeNode(val)

#     return org

# root = TreeNode(4)
# root.left = TreeNode(2)
# root.right = TreeNode(7)
# root.left.left = TreeNode(1)
# root.left.right = TreeNode(3)

# val = 5
# def display(root, level=0):
#     if root is None:
#         return

#     display(root.right, level + 1)
#     print("    " * level + str(root.val))
#     display(root.left, level + 1)

# display(root)


# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#         prev=None
# def find(root,low,high):
#     if root is None:
#         return 
#     if root.val<low or root.val>high:
#         return False
#     lef=find(root.left,low,root.val)
#     rig=find(root.right,root.val,high)
#     if lef ==False or rig==False:
#         return False
#     else:
#         return True
        

# root = TreeNode(5)
# root.left = TreeNode(1)
# root.right = TreeNode(7)
# root.right.left = TreeNode(4)
# root.right.right = TreeNode(8)

# result = find(root, float('-inf'), float('inf'))
# print(result)



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root):
#     global count
#     if root is None:
#         return 
#     find(root.left)
#     count+=1
#     if count==k:
#         print(root.val)
#         return
#     find(root.right)


# root = TreeNode(3)
# root.left = TreeNode(1)
# root.right = TreeNode(4)
# root.left.right = TreeNode(2)

# k = 1
# count = 0
# find(root)


# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root):
#     curr = root
#     stack = []

#     while curr or stack:
#         while curr:

#             stack.append(curr)
#             curr=curr.left
#         a=stack.pop()
#         print(a.val)
#         curr=a.right  


# root = TreeNode(5)
# root.left = TreeNode(3)
# root.right = TreeNode(6)

# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)

# root.right.right = TreeNode(7)

# k = 9

# find(root)

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root):
#     curr = root
#     curr1 = root
#     stack = []
#     stack1 = []

#     # Initialise both iterators
#     while curr:
#         stack.append(curr)
#         curr = curr.left

#     while curr1:
#         stack1.append(curr1)
#         curr1 = curr1.right

#     a = stack.pop()
#     b = stack1.pop()

#     while a.val < b.val:
#         total = a.val + b.val

#         if total == k:
#             print("True")
#             return

#         elif total < k:
#             curr = a.right

#             while curr:
#                 stack.append(curr)
#                 curr = curr.left

#             if not stack:
#                 break

#             a = stack.pop()

#         else:
#             curr1 = b.left

#             while curr1:
#                 stack1.append(curr1)
#                 curr1 = curr1.right

#             if not stack1:
#                 break

#             b = stack1.pop()

#     print("False")

    


# root = TreeNode(5)
# root.left = TreeNode(2)
# root.right = TreeNode(6)

# root.left.left = TreeNode(2)
# root.left.right = TreeNode(4)

# root.right.right = TreeNode(8)

# k = 9

# find(root)



# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def find(root):
#     root1=root
#     stack=[]
#     minn=float('inf')
#     prev=None
#     while stack or root1:
#         while root1:
#             stack.append(root1)
#             root1=root1.left
#         a=stack.pop()
#         if prev is not None:
#             minn=min(minn,a.val-prev.val)
#         prev=a
#         root1=a.right
            
#     return minn    
        

    

# root = TreeNode(7)
# root.left = TreeNode(3)
# root.right = TreeNode(12)

# root.left.left = TreeNode(1)
# root.left.right = TreeNode(5)

# root.right.left = TreeNode(9)
# root.right.right = TreeNode(15)

# print(find(root))


# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# prev=None
# first=0
# found=False
# def find(root):
    
#     if root is None:
#         return
#     find(root.left)
#     if prev is not None:
#         if found is False:
#             if prev.val>root.val:
#                 first=prev.val
#                 found=True
#         if found is True:
#             if prev.val>root.val:
#                 second=prev.val
                            
            
# root = TreeNode(3)
# root.left = TreeNode(1)
# root.right = TreeNode(4)

# root.right.left = TreeNode(2)

# print(find(root))



# nums=[1,1,1,1,1,1,2,2,2,2,3,3,3,4]
# i=0
# count=1
# for j in range(1,len(nums)):
#     if count<2:
#         nums[i]=nums[j]
            
            
    
# print(nums)
    
    
# nums=[0,1,2,2,3,0,4,2] 
# val = 2

# i=0 
# for j in range(len(nums)):
#     if nums[j]!=val:
#         nums[i]=nums[j]
#         i+=1
# print(i)           

# nums = [0,1,0,3,12]
# i=0
# for j in range(len(nums)):
#     if nums[j]!=0:
#         nums[i],nums[j]=nums[j],nums[i]
#         i+=1
    # elif nums[j]!=0:
    #     nums[i],nums[j]=nums[j],nums[i]
     
# print(nums)


# nums = [3,1,3,4,3]
# k = 6
# nums.sort()
# l=0
# count=0
# r=len(nums)-1
# while l<r:
#     if nums[l]+nums[r]==k:
#         count+=1
#         l+=1
#         r-=1
#     elif nums[l]+nums[r]>k:
#         r-=1
#     else:
#         l+=1
# print(count)

# nums=[1,8,6,2,5,4,8,3,7]
# l=0
# best=0
# r=len(nums)-1
# while l<r:
#     width=r-l
#     height=min(nums[l],nums[r])
#     mul=width*height
#     best=max(best,mul)
#     if nums[l]<nums[r]:
#         l+=1
#     else:
#         r-=1
# print(best)
    
    
# nums = [3,2,2,1]
# limit = 3
# l=0
# count=0
# r=len(nums)-1
# while l<=r:
#     if nums[l]+nums[r]<=limit:
#          count+=1
#          l+=1
#          r-=1      
#     elif nums[l]>=nums[r]:
#         count+=1
#         l+=1
#     else:
#         count+=1
#         r-=1
# print(count) 
     
# nums = [1,0,1,0,1]
# k = 2
# count=0
# pre=0
# freq={0:1}
# for i in range (len(nums)):
#     pre+=nums[i]
#     check=pre-k
#     if check in freq:
#         count+=freq[check]
#     freq[pre]=freq.get(pre,0)+1
    
# print(count)         
# nums = [2, 4, 6, 8]
# k = 4
# count=0
# pre=0
# freq={0:1}
# for i in range(len(nums)):
#     pre+=nums[i]
#     check=pre%k
#     if check in freq:
#         count+=freq[check]
      
#     freq[check]=freq.get(check,0)+1
# print(count)     

# nums = [0,1,1,1,1,1,0,0,0]
# best=0
# pre=0
# freq={0:-1}
# for i in range(len(nums)):
#     if nums[i]==0:
#         nums[i]=-1
#     pre+=nums[i]
#     if pre in freq:
#         best=max(best,i-freq[pre])
#     else:
#         freq[pre]=i
# print(freq)



import heapq

heap = []

# heapq.heappush(heap, 5)
# heapq.heappush(heap, 2)
# heapq.heappush(heap, 8)
# heapq.heappush(heap, 1)

# print(heap)
# nums = [3,2,1,5,6,4] 
# k = 2
# for i in range(k):
#     heapq.heappush(heap, nums[i])
# for i in range(k,len(nums)):
#     if nums[i]<=(heap[0]):
#         continue
#     heapq.heappop(heap)
#     heapq.heappush(heap,nums[i])
# print(heap[0])






#include <stdio.h>
#include <string.h>

#define D 256
#define Q 101

# int main() {
#     char text[200], pat[100];
#     int n, m, p = 0, t = 0, h = 1;
#     int i, j, found = 0;

#     printf("Enter text: ");
#     scanf(" %[^\n]", text);

#     printf("Enter pattern: ");
#     scanf(" %[^\n]", pat);

#     n = strlen(text);
#     m = strlen(pat);

#     if (m > n) {
#         printf("Pattern not found\n");
#         return 0;
#     }

#     // Calculate h
#     for (i = 0; i < m - 1; i++)
#         h = (h * D) % Q;

#     // Calculate initial hashes
#     for (i = 0; i < m; i++) {
#         p = (D * p + pat[i]) % Q;
#         t = (D * t + text[i]) % Q;
#     }

#     // Search pattern
#     for (i = 0; i <= n - m; i++) {

#         if (p == t) {
#             for (j = 0; j < m; j++) {
#                 if (text[i + j] != pat[j])
#                     break;
#             }

#             if (j == m) {
#                 printf("Pattern found at index %d\n", i);
#                 found = 1;
#             }
#         }

#         // Update rolling hash
#         if (i < n - m) {
#             t = (D * (t - text[i] * h) + text[i + m]) % Q;

#             if (t < 0)
#                 t += Q;
#         }
#     }

#     if (found == 0)
#         printf("Pattern not found\n");

#     return 0;
# }


    
import heapq
from collections import Counter

# nums = [1, 2, 2, 3,3]
# k = 2

# freq = Counter(nums)
# heap = []

# for num, count in freq.items():
#     heapq.heappush(heap, (count, num))

#     if len(heap) > k:
#         heapq.heappop(heap)

# result = []

# while heap:
#     result.append(heapq.heappop(heap)[1])

# print(result)    




# nums = [1, 2, 2, 3,3]
# k = 2
# result=[]
# freq = Counter(nums)
# heap = []
# check=0
# for number, count in freq.items():
#     if check<2:
#         heapq.heappush(heap, (count, number))
#         check+=1
#         continue
#     if heap[0][0] < count:


#         heapq.heappop(heap)
#         heapq.heappush(heap, (count, number))
# while heap:
#     result.append(heapq.heappop(heap)[1])
        
        
# print(result)    


# words = ["dog", "cat", "dog", "apple", "cat", "dog", "apple"]
# k = 2
# result=[]
# freq=Counter(words)
# check=0
# for word , count in freq.items():
#     if check<k:
#         heapq.heappush(heap,(count,word))
#         check+=1
#         continue
#     if heap[0][0]==count:
#         if heap[0][1]< word:
#             continue
#         else:
#             heapq.heappop(heap)
#             heapq.heappush(heap,(count,word))

#     elif heap[0][0]>count:
#         continue
#     else:
#         heapq.heappop(heap)
#         heapq.heappush(heap,(count,word))       
# while heap:
#     result.append(heapq.heappop(heap)[1])
        
# result.reverse()        
# print(result)           



# s = "tree"
# result=''
# freq=Counter(s)
# check=0
# for word, count in freq.items():
#     heapq.heappush(heap,(count,word))
      
# while heap:
#     count, char = heapq.heappop(heap)
#     for i in range(count):
#         result+=char

# result=result[::-1]
# print(result)           




# import math



# points = [[1,3],[-2,2]]
# k = 1
# check=0
# result=[]
# def fun(point):
#     output=math.dist(point, [0, 0])
#     return output
# for i in range(len(points)):
#     if check<k:
#         count=fun(points[i])
#         heapq.heappush(heap,(-count,points[i]))
#         check+=1
#         continue
#     count=fun(points[i])
#     heapq.heappush(heap,(-count,points[i]))
#     heapq.heappop(heap)
# while heap:
#     result.append(heapq.heappop(heap)[1])
# print(result)
    

    
    
    
    
# nums = [1, 2, 3, 4, 5]
# k = 4
# x = 3
# result=[]
# heap=[]
# check=0
# for i in range(len(nums)):
#     if check<k:
#         dist=abs(nums[i]-x)

#         heapq.heappush(heap,(-dist,nums[i]))
#         check+=1
#         continue
    
#     dist=abs(nums[i]-x)
#     if dist==-(heap[0][0]):

#         if nums[i]<heap[0][1]:
#             heapq.heappush(heap,(-dist,nums[i]))
#         else:
#             continue
   
#     heapq.heappush(heap,(-dist,nums[i]))
#     heapq.heappop(heap)
# while heap:
#     result.append(heapq.heappop(heap)[1])
# result.sort()
# print(result)
        
                     



# s = "aaabbc"

# freq = Counter(s)

# pq = [(-count, char) for char, count in freq.items()]
# p=heapq.heapify(pq)

# result = []
# while pq:
#     p=heapq.heappop(pq)
#     if not result or result[-1]!=p:
#         result.append(p[1])
#         p = (p[0] + 1, p[1])
#         if p[0]<0:
#             heapq.heappush(pq,p)
#     else:
#         p1=heapq.heappop(pq)
#         result.append(p1[0])
#         p1=(p1[0]+1,p1[1])
#         if p1[1]<0:
#             heapq.heappush(pq,p1)
#         heapq.heappush(pq,p)        
        
        
# answer = "".join(result)
# print(answer)              



# import heapq
# from collections import Counter

# tasks = ["A", "A", "A", "B", "B", "B"]
# n = 2

# freq = Counter(tasks)

# heap = [-count for count in freq.values()]
# heapq.heapify(heap)

# time = 0

# while heap:
#     temp = []
#     cycle = n + 1

#     while cycle > 0 and heap:
#         count = heapq.heappop(heap)

#         if count < -1:
#             temp.append(count + 1)

#         time += 1
#         cycle -= 1

#     for count in temp:
#         heapq.heappush(heap, count)

#     if heap:
#         time += cycle

# print(time)


import heapq
from collections import Counter
from typing import List

# class Solution:
#     def leastInterval(self, tasks: List[str], n: int) -> int:
#         freq = Counter(tasks)

#         # max heap
#         pq = [-count for count in freq.values()]
#         heapq.heapify(pq)

#         time = 0

#         while pq:
#             temp = []

#             for i in range(n + 1):

#                 if pq:
#                     freq = -heapq.heappop(pq)
#                     freq -= 1

#                     if freq > 0:
#                         temp.append(freq)

#                 time += 1

#                 if not pq and not temp:
#                     break

#             for freq in temp:
#                 heapq.heappush(pq, -freq)

#         return time



# stones = [10, 8, 7, 5, 3]
# heap = [-stone for stone in stones]
# heapq.heapify(heap)

# while len(heap)>1:
    
#     x = -heapq.heappop(heap)
#     y = -heapq.heappop(heap)
    
#     z=-heapq.heappop(heap)
#     heapq.heappush(heap,-z)
# if heap:
#     print(-heap[0])
# else:
#     print(0)
    

# nums = [3,2,1,5,6,4]
# k = 2
# heap=[]   
# for i in range(len(nums)):
#     if i<k:
#         heapq.heappush(heap,nums[i])
#         continue
#     heapq.heappush(heap,nums[i])
#     heapq.heappop(heap) 
# print(heap[0])     
                      
                            

# nums = [1,1,1,2,2,3]
# k = 2
# res=[]
# heap=[]
# freq=Counter(nums)
# for number , count in freq.items():
#     if len(heap)<k:
#         heapq.heappush(heap,(count,number))
#         continue
#     heapq.heappush(heap,(count,number))
#     heapq.heappop(heap)    
    
# while heap:    
#     res.append(heapq.heappop(heap)[1])
# print(res)                
import heapq
from typing import List

# class Solution:
#     def findRelativeRanks(self, score: List[int]) -> List[str]:
#         heap = []
#         count = 1

#         for index, value in enumerate(score):
#             heapq.heappush(heap, (-value, index))

#         res = [""] * len(score)

#         while heap:
#             val, idx = heapq.heappop(heap)

#             if count == 1:
#                 res[idx] = "Gold Medal"
#             elif count == 2:
#                 res[idx] = "Silver Medal"
#             elif count == 3:
#                 res[idx] = "Bronze Medal"
#             else:
#                 res[idx] = str(count)

#             count += 1

#         return res
from collections import Counter
import heapq

# tasks = ["A","A","A","B","B","B"]
# n = 2

# freq = Counter(tasks)

# heap = [(-count, task) for task, count in freq.items()]
# heapq.heapify(heap)

# next_available = {"A":1,"B":1}

# time = 0

# while heap:
#     time += 1

#     temp = []
#     scheduled = False
#     while heap:
#         count,word=heapq.heappop(heap)
#         if time>=next_available[word]:
#             count+=1
#             next_available[word]=n+1+time
#             if count<0:
#                 heapq.heappush(heap,(count,word))
#             scheduled = True
#             break    
#         temp.append((count, word))
#     for t in temp:
#             heapq.heappush(heap, t)
# print(time)            


# nums=[1,2,3,6,2,3,4,7,8]

# freq=Counter(nums)
# gr=3
# yenasu=0
# last=0
# heap = [(count, number) for number, count in freq.items()]
# heapq.heapify(heap)
# ress=[]

# while heap:
#     if last>=gr:
#         print(True)
#         break
    
#     count,number=heapq.heappop(heap)
#     if yenasu>=gr:
#         last+=1
#         yenasu=1
#     elif not ress:
#         ress.append(number)
#         yenasu+=1
#     elif ress[-1]<=number:
        
        
        
#         yenasu+=1
#         ress.append(number)
    
#         count-=1
#         if count>0:
#             heapq.heappush(heap,(count,number))
#     else:
#         heapq.heappush(heap,(count,number))
        
        
# else:
#     print(False)
        
        
# print(ress)        
        
        
from collections import Counter
import heapq

# nums = [1,2,3,6,2,3,4,7,8]

# freq = Counter(nums)

# gr = 3

# yenasu = 0
# last = 0

# heap = [(number, count) for number, count in freq.items()]
# heapq.heapify(heap)

# ress = []

# while heap:

#     if last >= gr:
#         print(True)
#         break

#     number, count = heapq.heappop(heap)
#     if yenasu>=gr:
#         last+=1
#         yenasu=1    
#     if not ress:
#         ress.append(number)
#         count -= 1
#         yenasu+=1
        

#         if count > 0:
#             heapq.heappush(heap, (number, count))

#     elif ress[-1] < number:
#         ress.append(number)
#         yenasu+=1
#         count -= 1

#         if count > 0:
#             heapq.heappush(heap,(number, count))

#     else:
#         heapq.heappush(heap, (number, count))
        

# else:
#     print(False)

# print(ress)     



   
   
# from collections import Counter
# import heapq

# nums = [1,2,3,6,2,3,4,7,8]
# groupSize = 3

# freq = Counter(nums)

# heap = list(freq.keys())
# heapq.heapify(heap)

# while heap:
#     start = heap[0]

#     for num in range(start, start + groupSize):

#         if freq[num] == 0:
#             print(False)
#             exit()

#         freq[num] -= 1

#         if freq[num] == 0:

#             if num != heap[0]:
#                 print(False)
#                 exit()

#             heapq.heappop(heap)

# print(True)

        
        
# heap=[]
# arr = [40,10,20,30]
# freq=Counter(arr)
# count=0
# same=0
# res=[0]*len(arr)
# for index, number in enumerate(arr):
#     heapq.heappush(heap, (number, index))
# while heap:
#     number,index=heapq.heappop(heap)
    
#     if same==number:
#         res[index]=count
#     else:
#         count+=1
#         res[index]=count
#         same=number
# print(res)        


# barcodes = [1,1,1,2,2,2]
# freq=Counter(barcodes)
# res=[]

# heap = [(-count,number) for number,count in freq.items()]
# heapq.heapify(heap)
# while heap:
#     count1,number1=heapq.heappop(heap)
#     if not res or res[-1]!=number1:

#         res.append(number1)
#         count1+=1
#         if count1<0:
#             heapq.heappush(heap,(count1,number1))
#     else:
#         count2,number2=heapq.heappop(heap)
#         res.append(number2)
#         count2+=1
#         if count2<0:
#             heapq.heappush(heap,(count2,number2))       
#         heapq.heappush(heap,(count1,number1))
        
# print(res)


# nums=[3,2,1]
# heap=[]
# freq=Counter(nums)
# for number,count in freq.items():
#     heapq.heappush(heap,(number,count))

# if len(heap)==2:
#     print(heap[-1][0])
# else:    
#     print(heap[0][1])    
    
# print(heap)


# nums = ['2','21','12','1']
# nums = [int(x) for x in nums]
# k = 3
# heap=[]
# for i in range(len(nums)):
#     if i<k:
#         heapq.heappush(heap,nums[i])
#         continue
#     heapq.heappush(heap,nums[i])
#     heapq.heappop(heap)
# print(heap[0])    

# import heapq

# nums = [5,4,5,3,4,6]
# k = 2

# distinct = set(nums)

# heap = []

# for num in distinct:
#     if len(heap) < k:
#         heapq.heappush(heap, num)
#         continue
#     heapq.heappush(heap,num)
#     heapq.heappop(heap)

# print(heap[0])


# tasks = ["A","A","A","B","B","C"]
# cooldown = 2
# freq=Counter(tasks)
# temp=[]
# res=[]
# step=0
# freq1={"A":1,"B":1,"C":1}
# heap=[(-count,number) for number,count in freq.items()]
# heapq.heapify(heap)
# while heap:
#     temp=[]
#     step+=1
#     sch=False
#     while heap:

#         fp, word = heapq.heappop(heap)
#         if freq1[word] <= step:
#             res.append(word)
#             freq1[word] = cooldown + 1 + step
#             sch=True
#             fp += 1
#             if fp < 0:
#                 temp.append((fp, word))
#             break
#         else:
#             temp.append((fp,word))

#     for word in temp:
#         heapq.heappush(heap,word)
#     if not sch:
#         res.append("idle")    
# print(res)
        
        
# ropes = [4, 3, 2, 6]

# heap=[(ropes[i]) for i in range(len(ropes))]
# cost=0
# heapq.heapify(heap)
# while len(heap)>1:
#        p1=heapq.heappop(heap)
#        p2=heapq.heappop(heap)
#        k=p1+p2
       
#        cost+=k
       
#        heapq.heappush(heap,(p1+p2))
# print(cost)

# nums = [1,1,2,2,3,3]
# teamSize = 3
# heap=[nums[i]for i in range(len(nums))]
# heapq.heapify(heap)
# output=0
# count=0
# check=0
# res=[]
# while heap:
#         if count<teamSize:
#             popp=heapq.heappop(heap)
#             if popp!=check+1:
#                 continue
#             count+=1
#             check+=1
#         if count==teamSize:
#             output+=1
#             count=0
#             if heap:
#                 k=heapq.heappop(heap)
#                 check=popp-1
#                 heapq.heappush(heap,popp)
            
# print(output)        
            
    
    
# nums = [1,1,2,2,3,3]
# teamSize = 3
# heap=[nums[i]for i in range(len(nums))]
# heapq.heapify(heap)
# output=0
# count=0
# check=0
# res=[]
# while heap:
#     for i in range(teamSize+1):
#         popp=heapq.heappop(heap)
#         if popp!=check+
# intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]]
# newInterval = [4,8]

# first1 = newInterval[0]
# end1 = newInterval[1]

# res = []

# for i in range(len(intervals)):

#     first2 = intervals[i][0]
#     end2 = intervals[i][1]

#     if end2 < first1:
#         res.append([first2, end2])

#     elif first2 > end1:
#         res.append([first1, end1])

#         first1 = first2
#         end1 = end2

#     else:
#         first1 = min(first1, first2)
#         end1 = max(end2, end1)

# res.append([first1, end1])

# print(res)



# firstList = [[10,12],[18,19]]

# secondList = [[1,6],[8,11],[13,17],[19,20]]
# i=0
# j=0
# res=[]
# while i <len(firstList) and j<len(secondList):
#     if firstList[i][0]<=secondList[j][1] and firstList[i][1]>=secondList[j][0]:
#         res.append([max(firstList[i][0],secondList[j][0]),min(firstList[i][1],secondList[j][1])])
#     if firstList[i][1]<secondList[j][1]:
#         i+=1
#     else:
#         j+=1


# intervals = [[1,11],[1,100],[2,12],[11,22]]
# intervals.sort(key=lambda x: x[1])
# start1=intervals[0][0]
# end1=intervals[0][1]
# count=0
# for i in range(1,len(intervals)):
#     start2=intervals[i][0]
#     end2=intervals[i][1]
#     if end1>start2:
#         count+=1

#     else:
  
#         end1=end2

        
# print(count)


# intervals =  [[1,6],[2,8],[7,12],[10,16]]
# intervals.sort(key=lambda x: x[1])
# start1=intervals[0][0]
# end1=intervals[0][1]
# count=0
# for i in range(1,len(intervals)):
#     start2=intervals[i][0]
#     end2=intervals[i][1]
#     if end1>=start2:
#         continue

#     else:
  
#         end1=end2
#         count+=1
# count+=1        
# if count==0:
#     count=len(intervals)
# print(count)        

# nums = [2, -5, 1, -4, 3, -2]
# best=0
# maxx=0
# best1=0
# for i in range(len(nums)):
#     best=max((best+nums[i]),(nums[i]))
#     best1=max(abs(best),best1)
#     maxx=max(best1,best)
# print(maxx)    


# nums = [-2, 3, -4]
# best=float('-inf')
# maxx=nums[0]  
# minn=nums[0]
# for i in range(len(nums)):
#     v1=nums[i]
#     v2=nums[i]*minn
#     v3=nums[i]*maxx
    
#     maxx=max(maxx,max(v1,v2))
#     minn=min(minn,min(v2,v3))
#     best=max(minn,maxx)
# print(best)    


# nums = [1, -2, 0, 3]
# best=nums[0]
# maxx=nums[0]
# deleted=False
# for i in range(1,len(nums)):
#     if not deleted:
#         if best+nums[i]<best:
#             deleted=True
#             continue
#     best=max(best+nums[i],nums[i])
        
#     maxx=max(maxx,best)
# print(maxx)    

  


# class Solution:
#     def maximumSum(self, arr: List[int]) -> int:

#         noDelete = arr[0]
#         oneDelete = float('-inf')
#         ans = arr[0]

#         for i in range(1, len(arr)):

#             curr = arr[i]

#             oneDelete = max(oneDelete + curr, noDelete)

#             noDelete = max(curr, noDelete + curr)

#             ans = max(ans, noDelete, oneDelete)

#         return ans


# nums =[5,-3,5]
# maxx=0
# take=0
# for i in range(len(nums)+1):
#     maxx=max(nums[i % len(nums)]+maxx,nums[i % len(nums)])
#     take=max(take,maxx)
    
# print(take)    


# nums = [-3, -2, -3]

# maxx = nums[0]
# globalmax = nums[0] 
# minn=nums[0]
# globalmin=nums[0]
# tot=sum(nums)
# for i in range(1, len(nums)):
#     maxx=max(maxx+nums[i],nums[i])
#     globalmax=max(maxx,globalmax)
    
#     minn=min(minn+nums[i],nums[i])
#     globalmin=min(globalmin,minn)
#     ans=tot-globalmin
# if globalmax<0:
#     print(globalmax)
# else:
#     print(max(ans,globalmax))
    
        
# print(ans)
# print(globalmin)
# print(globalmax)
# print(max(ans,globalmax))

# nums = [7,6,4,3,1]
# minn=nums[0]
# maxx=0
# profit=0
# for i in range(1,len(nums)):
#     profit=nums[i]-minn
#     minn=min(nums[i],minn)
#     if profit<0:
#         continue
#     else:
#         maxx=max(maxx,profit)

# print(maxx)        
    
    
# nums = [5,4,-1,7,8]
# count=0
# high=nums[0]
# best=0
# for i in range(1,len(nums)):
#     if nums[i]<0:
#         count+=1
#     high=max(nums[i]+high,nums[i])
#     best=max(best,high)
# if count>=1:
#     print(best)
# else:
#     print(-1)





# nums = [5, 2, -10, 4, 3]

# best = float('-inf')
# maxx = float('-inf')

# for i in range(len(nums)):
#     best = max(best + nums[i], nums[i])
#     maxx = max(maxx, best)

# print(maxx)    


# nums = [ -2, 3, -4]
# cur_max=nums[0]
# final_max=nums[0]
# cur_min=nums[0]
# final_min=nums[0]
# final=nums[0]
# count=0
# for i in range(1,len(nums)):
#     if nums[i]==0:
#         continue
#     cur_max=max(nums[i]*cur_max,nums[i])

#     final_max=max(final_max,cur_max)

    
#     cur_min=min(nums[i]*cur_min,nums[i])
#     final_min=min(final_min,cur_min)

#     final=max(final,max(final_max,final_min))
# print(final)    


# nums = [-1, -2]*7
# k = 3
# best = float('-inf')
# maxx = float('-inf')

# for i in range(len(nums)):
#     best = max(best + nums[i], nums[i])
#     maxx = max(maxx, best)

# print(maxx) 


# nums = [3, -2, 5, -1, 4]
# k = 3
# best = float('-inf')
# maxx = float('-inf')

# for i in range(len(nums)):
#     best = max(best + nums[i], nums[i])
#     maxx = max(maxx, best)

# print(maxx) 


# nums = [-4, -4, -4, -4]
# cur_max = nums[0]
# final_max = nums[0]

# cur_min = nums[0]
# final_min = nums[0]

# final = nums[0]

# for i in range(1, len(nums)):
    
#     cur_max=max(cur_max*nums[i],nums[i])
#     minn=cur_min
#     cur_min=min(minn*nums[i],nums[i])
#     cur_max2=max(minn*nums[i],nums[i])
#     maxxx=max(cur_max2,cur_min,cur_max)
#     final=max(final,maxxx)
# print(final)



# nums = [-2, 3, -4]

# minending = nums[0]
# maxending = nums[0]
# res = nums[0]

# for i in range(1, len(nums)):
#     v1 = nums[i]
#     v2 = minending * nums[i]
#     v3 = maxending * nums[i]

#     maxending = max(v1, v2, v3)
#     minending = min(v1, v2, v3)

#     res = max(res, maxending)

# print(res)


# nums = [1, -3, 2, 3, -4]
# cur_max=nums[0]
# abss=abs(nums[0])
# cur_min=nums[0]
# for i in range(1,len(nums)):
#     maxx=cur_max
#     minn=cur_min
#     cur_max=max(nums[i]+maxx,nums[i],nums[i]+minn)
#     cur_min=min(nums[i]+maxx,nums[i],nums[i]+minn)
#     v1=max(nums[i],abs(cur_max),abs(cur_min))
#     abss=max(abss,v1)
# print(abss)



# nums = [-5, -2, -8]


# cur=nums[0]
# maxx=nums[0]
# first=0
# lastt=0
# cur_max=0
# for i in range(1,len(nums)):
#     cur=max(nums[i]+cur,nums[i])
    
#     maxx=max(maxx,cur)
#     if cur==nums[i]:
#         first=i
#     if cur>=maxx:
#         lastt=i
#         cur_max=maxx
# print(maxx)
# print(first)
# print(lastt)


# nums = [3, -2, 5, -1, 4]
# cur=nums[0]
# final=nums[0]
# last=nums[0]
# for i in range(1,len(nums)):
#     cur=max(nums[i]+cur,nums[i])
#     final=max(final,cur)
    
#     if i%2!=0:
#         last=max(last,cur)
        
        
        
# print(last)



    
# s = "abc"
# chars = "abc"
# vals = [-1, -1, -1]

# nums = [ord(char) - ord('a') + 1 for char in s]

# for i, char in enumerate(s):
#     if char in chars:
#         nums[i] = vals[chars.index(char)]
# best = float('-inf')
# maxx = float('-inf')

# for i in range(len(nums)):
#     best = max(best + nums[i], nums[i])
#     maxx = max(maxx, best)

# if maxx<0:
#     print(0)
# else:
#     print(maxx)

# nums = [12,17,15,13,10,11,12]

# best = nums[0]
# maxx = nums[0]

# for i in range(1, len(nums)):
#     if nums[i-1] < nums[i]:
#         best = max(nums[i] + best, nums[i])
#     else:
#         best = nums[i]

#     maxx = max(maxx, best)

# print(maxx)
        
    
# nums = [-1, 0, 3, 5, 9, 12]
# target = 12
# left=0
# right=len(nums)-1
# while left<=right:
#     mid=(left+right)//2
#     if nums[mid]==target:
#         print(mid)
#         break
#     elif nums[mid]>target:
#         right=mid-1
#     else:
#         left=mid+1

# nums = [4, 5, 6, 7, 0, 1, 2]
# target = 2
# left=0
# right=len(nums)-1
# while left<=right:
#     mid=(left+right)//2
#     if nums[mid]==target:
#         print(mid)
#         break
#     elif nums[mid]>=nums[left]:
#         if nums[left]<=target<nums[mid]:
#             right=mid-1
#         else:
#             left=mid+1
#     else:
#         if nums[right]>=target>nums[mid]:
#             left=mid+1
#         else:
#             right=mid-1


# nums = [4, 5, 6, 7, 0, 1, 2]
# left = 0
# right = len(nums) - 1

# while left < right:
#     mid = (left + right) // 2
#     if nums[mid] > nums[right]:
#         left = mid + 1
#     else:
#         right = mid

# print(nums[left])

# x=28
# left=0
# right=x
# ans=float('-inf')
# while left<=right:
#     mid=(left+right)//2
#     if mid*mid==x:
#         print(True)
#         break
#     if mid*mid>=x:

#         right=mid-1
#     else:
#         ans=mid
#         left=mid+1
# else:
#     print(False)


    
# nums = [3, 6, 7, 11]
# h = 8

# left = 1
# right =max(nums)
# ans=float('-inf')
# while left <= right:
#     count=0
#     mid = (left + right) // 2    
#     for num in nums:
#         count += (num + mid - 1) // mid
        
            
#     if count<=h:
#         ans=mid
#         right=mid-1
#     else:
#         left=mid+1
# print(ans)


# nums=[1, 2, 3, 1, 1]
# days=4
# left = max(nums)
# right =sum(nums)
# ans=float('-inf')
# day=0
# while left <= right:
#     mid=(left+right)//2
#     count=0
#     day=1

#     for i in range(len(nums)):
#         count+=nums[i]
#         if count>mid:
#             day+=1
#             count=nums[i]
#     if day>days:
#         left=mid+1
#     else:
#         right=mid-1
#         ans=mid
# print(ans)        



# nums=[1, 2, 3, 1, 1]
# days=4
# left = max(nums)
# right =sum(nums)
# ans=float('-inf')
# day=0
# while left <= right:
#     mid=(left+right)//2
#     count=0
#     day=0

#     for i in range(len(nums)):
#         count+=nums[i]
#         if count>mid:
#             day+=1
#             count=nums[i]
#     if day>days:
#         left=mid+1
#     else:
#         right=mid
#         ans=mid
# print(ans)

# nums = [1, 2, 3, 4, 5]
# k=2
# left=max(nums)
# right=sum(nums)
# ans=0
# while left<=right:
#     mid=(left+right)//2
#     count=0
#     k1=1
#     for i in range(len(nums)):
#         count+=nums[i]
#         if count>mid:
#             k1+=1
#             count=nums[i]
#     if k1>k:
#         left=mid+1
        
#     else:
#         ans=mid
#         right=mid-1
# print(ans)        


# nums=[1, 2, 3, 1, 1]
# days=4
# left = max(nums)
# right =sum(nums)
# ans=float('-inf')
# day=0
# while left <= right:
#     mid=(left+right)//2
#     count=0
#     day=0

#     for i in range(len(nums)):
#         count+=nums[i]
#         if count>mid:
#             day+=1
#             count=nums[i]
#     if day>days:
#         left=mid+1
#     else:
#         right=mid
#         ans=mid
# print(ans)

# x=28
# left=0
# right=x
# ans=float('-inf')
# while left<=right:
#     mid=(left+right)//2
#     if mid*mid==x:
#         print(True)
#         break
#     if mid*mid>=x:

#         right=mid-1
#     else:
#         ans=mid
#         left=mid+1
# else:
#     print(False)\\
    
    
    
# nums=[1,2,3,4,5]
# res=[-1]*len(nums)
# stack=[]
# for i in range(len(nums)):
#     while stack and nums[i]>nums[stack[-1]]:
#         k=stack.pop()
#         res[k]=nums[i]
#     stack.append(i)
# print(res)




# nums = [30, 40, 50, 60]
# res=[0]*len(nums)
# stack=[]

# for i in range(len(nums)):
#     while stack and nums[i]>nums[stack[-1]]:
#         k=stack.pop()
#         res[k]=i-k
#     stack.append(i)
# print(res)    

# nums=  [0, 80, 60, 70, 60, 75, 85]
# res=[1]*len(nums)
# stack=[]
# for i in range(len(nums)):
#     while stack and nums[i]>=nums[stack[-1]]:
#         k=stack.pop()
#     if stack:
#         res[i]=i-stack[-1]
#     else:
#         res[i]=i+1
#     stack.append(i)
# print(res)    

# nums=[4,5,2,10,8]
# res=[-1]*len(nums)
# stack=[]
# k=0
# for i in range(len(nums)):
#     while stack and  nums[i]<nums[stack[-1]]:
#         k=stack.pop()
#     if stack:
#         res[i]=nums[stack[-1]]
#     else:
#         res[i]=-1
#     stack.append(i)
# print(res)    


# nums=[3,5,-6,2,-1,4]
# stack=[]

# for i in range(len(nums)):
#     if nums[i]<0:
#         while stack and abs(nums[i])>stack[-1] :
#             stack.pop()
#         if stack and stack[-1]>0:
#             if stack and stack[-1]==abs(nums[i]):
#                 stack.pop()
#         else:
#             stack.append(nums[i])
#     else:
#             stack.append(nums[i])            
# print(stack)


num = "12345"
k = 2
nums=list(num)
stack=[nums[0]]
for i in range(1,len(nums)):

        while stack and stack[-1]>nums[i] and k>0:
            stack.pop()
            k-=1
        
        else:
            stack.append(nums[i])
if k > 0:
    stack = stack[:-k]

res = "".join(stack).lstrip('0') or '0'
print(res)  # "200"
