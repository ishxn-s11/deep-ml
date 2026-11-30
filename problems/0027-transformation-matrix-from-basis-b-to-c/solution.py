def transform_basis(B: list[list[int]], C: list[list[int]]) -> list[list[float]]:
    n=len(C)
    aug=[[float(x) for x in C[i]]+[float(i==j) for j in range(n)]
        for i in range(n)]

    for i in range(n):
        pivot=i
        for j in range(i+1,n):
            
            if abs(aug[j][i])>abs(aug[pivot][i]):
                pivot=j

        aug[i],aug[pivot]=aug[pivot],aug[i]
        divisor=aug[i][i]

        for j in range(2*n):
            aug[i][j]/=divisor

        for k in range(n):
            
            if k!=i:
                factor=aug[k][i]
                
                for j in range(2*n):
                    aug[k][j]-=factor*aug[i][j]

    C_inv=[row[n:] for row in aug]
    P=[[0.0]*n for _ in range(n)]

    for i in range(n):

        for j in range(n):
            
            for k in range(n):
                P[i][j]+=C_inv[i][k]*B[k][j]

    return P
