import numpy as np
from app import *
def generate_input(num):
    
    inputs_hex_dir = 'hex_files/stimulus.hex'
    with open(inputs_hex_dir, 'w') as inputs_hex: 
        for i in range(num): 
            input_dir = f'inputs/input{i}.txt'
            input_content = np.random.choice(256, INPUT_SIZE*INPUT_SIZE)
            with open(input_dir, 'w') as input_file:
                for j in range(INPUT_SIZE*INPUT_SIZE):
                    input_file.write(f'{input_content[j]:02x}\n') 
                    inputs_hex.write(f'{input_content[j]:02x}') 
            inputs_hex.write('\n') 
            input_file.close()

def generate_sbox_output(num):
    outputs_hex_dir = 'hex_files/expected_results.hex'
    sbox = load_matrix('txt_files/sbox.txt', SBOX_SIZE) # load sbox
    
    with open(outputs_hex_dir, 'w') as outputs_hex:
        for i in range(num):
            input_dir = f'inputs/input{i}.txt'
            output_dir = f'outputs/sbox_outputs/output{i}.txt'
            with open(input_dir, 'r') as input_file:  
                with open(output_dir, 'w') as output_file:
                    output_matrix = load_matrix(input_dir, INPUT_SIZE) # load input matrix
                    output_content = SubBytes(output_matrix, sbox).flatten().astype(int)
                    for j in range(INPUT_SIZE*INPUT_SIZE):
                        output_file.write(f'{output_content[j]:02x}\n') 
                        outputs_hex.write(f'{output_content[j]:02x}')
            outputs_hex.write('\n')
def main():
    generate_input(100)
    generate_sbox_output(10)
if __name__ == "__main__":
    main()