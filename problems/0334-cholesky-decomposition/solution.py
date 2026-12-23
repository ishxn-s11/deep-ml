import numpy as np

def cholesky_decomposition(A):
    """
    Perform Cholesky decomposition on a symmetric positive-definite matrix.
    
    Args:
        A: A symmetric positive-definite matrix (2D list or numpy array)
    
    Returns:
        L: Lower triangular matrix such that A = L @ L.T as a 2D list,
           or -1 if decomposition is not possible
    """
    # Your code here
    pass
    
    try:
        A=np.asarray(A,dtype=float)

        if A.ndim!=2 or A.shape[0]==0:
            
            return -1

        if A.shape[0]!=A.shape[1]:

            return -1

        if not np.all(np.isfinite(A)):

            return -1

        if not np.allclose(A, A.T,rtol=1e-9,atol=1e-9):

            return -1

        L=np.linalg.cholesky(A)

        return L.tolist()

    except (ValueError,TypeError,np.linalg.LinAlgError):
        
        return -1