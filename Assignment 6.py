import time
import numpy as np
start_time = time.time()
python_list = list(range(1000000))
python_result = []
for num in python_list:
    python_result.append(num * 2)
end_time = time.time()
print("Time for Python  list:", end_time - start_time, "seconds")

start_time = time.time()

numpy_array = np.arange(1000000)
numpy_result = numpy_array * 2

end_time = time.time()
print("Time for NumPy array:", end_time - start_time, "seconds")