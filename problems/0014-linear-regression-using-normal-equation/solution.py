import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    X=np.array(X,dtype=float)
    y=np.array(y,dtype=float)
    XT=X.T
    A=XT @ X
    b=XT @ y
    theta=np.linalg.solve(A,b)
    theta=np.round(theta,4)

    return theta.tolist()