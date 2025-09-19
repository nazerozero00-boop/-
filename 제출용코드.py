#구현[상하좌우]
N = int(input())   
go = input().split()
x = 1
y = 1

for i in range(0,len(go)):
    if go[i] == "L" and y>1  :
        y = y - 1
    elif go[i] == "R" and y<N:
        y = y + 1
    elif go[i] == "U" and x > 1:
        x = x - 1
    elif go[i] == "D" and x<N:
        x = x + 1 
print(f"{x} {y}")

#[DFS]음료수 얼려먹기
def dfs(x,y,n,m,road):
    if x < 0 or x>=n or y < 0 or y >= m:
        return
       
    elif road[x][y] == 0:
        road[x][y] = 1
        dfs(x-1,y,n,m,road)
        dfs(x+1,y,n,m,road)
        dfs(x,y-1,n,m,road)
        dfs(x,y+1,n,m,road)
        return False
    

    elif road[x][y] == 1:
        return True 

#0,1 입력받기
N, M = map(int,input().split())
tray = []
for _ in range(N):
    tray.append(list(map(int,input())))

#아이스크림 개수 세기 
count = 0

for i in range(N):
    for j in range(M):
        if dfs(i,j,N,M,tray) == False:
            count += 1 
        
print(count)
        

#정렬
N, K = map(int,input().split())
while True:
    N, K = map(int,input().split())
    if 0 <= K <= N:
        break   
input_A = list(map(int,input().split()))
input_B = list(map(int,input().split()))
A = sorted(input_A)
B = sorted(input_B,reverse=True)

for i in range(K):
    if A[i] < B[i]:
        A[i] = B[i]
    else:
        break

print(sum(A))

#동적계획법
def fibo(x):
    if x == 0:
        return 0
    if x == 1 or x == 2:
        return 1
    i = 0
    j = 1
    for _ in range(x-1):
        i , j = j, i+j
    return j

n = int(input())
for count in range(n):
    print(fibo(count),end=' ')

#최단경로
N,M = map(int,input().split())
inf = float('inf')
graph = [[inf]*(N+1) for _ in range(N+1)]
for i in range(1,N+1):
    graph[i][i] = 0
for _ in range(M):
    a, b = map(int,input().split())
    graph[a][b] = 1
    graph[b][a] = 1 
    
X,K = map(int,input().split())

for mid in range(1,N+1):
    for start in range(1,N+1):
        for end in range(1,N+1):
                graph[start][end] = min(graph[start][end],graph[start][mid] + graph[mid][end])
           
D = graph[1][X] + graph[X][K]
if graph[X][K] == inf :
    print(-1)
else:
    print(D)

#이진탐색
def bin_find(dduk,guest):
    low = 0
    high = max(dduk)
    H = 0

    while low <= high:
        total = 0
        mid = (low + high) // 2  
        for i in range(len(dduk)):
            if dduk[i] > mid:
                total += dduk[i] - mid
                
    
        if total >= guest:
            H = mid
            low = mid + 1             
        else:
            high = mid - 1
    
    return H


N,M = map(int,input().split())
cake_high = list(map(int,input().split()))
print(bin_find(cake_high,M))

#BFS
N,M = map(int,input().split())
miro = []
for i in range(N):
    STR = input()
    miro.append([int(s)for s in STR])
miro[0][0] = 1

queue = [(0,0)]

dx = [-1,1,0,0]
dy = [0,0,-1,1]
    
while queue:
    current_R, current_C = queue.pop(0)
    if current_R == N - 1 and current_C == M - 1:
        print(miro[N-1][M-1])
        break 

    for i in range(4):
        next_R = current_R + dx[i]
        next_C = current_C + dy[i]
    
        if 0 <= next_R < N and 0 <= next_C < M and miro[next_R][next_C] == 1:
            miro[next_R][next_C] = miro[current_R][current_C] + 1
            queue.append((next_R,next_C))
            





        



