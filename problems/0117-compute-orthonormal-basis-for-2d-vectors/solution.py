import numpy as np

def orthonormal_basis(vectors: list[list[float]], tol: float = 1e-10) -> list[np.ndarray]:
    # Your code here
    pass

    basis=[]

    for v in vectors:
        v=np.array(v,dtype=float)

        for u in basis:
            v=v-np.dot(v,u)*u

        norm=np.linalg.norm(v)

        if norm>tol:
            basis.append(v/norm)

    return basis