import numpy as np 
ROUNDS = 10
INPUT_SIZE = 4
SBOX_SIZE = 16
matrix = np.zeros((4,4)) # matrix that will be changed
    
    
def SubBytes(matrix, sbox):
    matrix = np.array(matrix, dtype=np.uint8)
    new_bytes = sbox [matrix // SBOX_SIZE, matrix % SBOX_SIZE ]
    matrix = new_bytes
    return matrix

def ShiftRows(state):
    """Perform the ShiftRows operation on the state matrix.
    
    Args:
        state (list of list of int): 4x4 matrix representing the state.
    """
    pass

def MixColumn():
    pass

def AddRoundKeys():
    pass

def expandKey():
    num_round_keys = ROUNDS + 1
    roundKeys = []

def load_matrix(matrix_filename, mat_size):
    matrix = np.zeros((mat_size, mat_size))
    with open(matrix_filename, 'r') as matrix_file:
        matrix_bytes = matrix_file.readlines()
        for byte_num, byte in enumerate(matrix_bytes):
            x = byte_num // mat_size # get x index in sbox 
            y = byte_num % mat_size  # get y index in sbox 
            matrix[x][y] = int(byte.strip(), 16) # convert hex to int  
        return matrix
    
def main():
    input = load_matrix('txt_files/input.txt', INPUT_SIZE)
    secret_key = load_matrix('txt_files/key.txt', INPUT_SIZE)
    sbox = load_matrix('txt_files/sbox.txt', SBOX_SIZE)
    print("================================ S-BOX is: ======================================\n")
    print(sbox)
    print("=================================================================================\n")
    print("=========================== New Input Matrix is: ================================\n")
    new_mat = SubBytes(input, sbox)
    print(new_mat)
    print("=================================================================================\n")

    #cipher_text 
if __name__ == "__main__":
    main()