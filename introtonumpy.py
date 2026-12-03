
import numpy as np

# Creating a 1D array
a=np.array([10,20,30,40])
b=np.array([20,3,60,20])
print("1D Array:", a)\
#PROG 1
#Mathematical operations on 1D Array
#multiplication
print("Multiplication of 1D Array with 2:", a*2)
#addition
print("Addition of 1D Arrays:", a+b)
#Statistical operations total,mean,max,min,median and standard deviation
#PROG 2
print("Total of 1D Array:", np.sum(a))
print("Mean of 1D Array:", np.mean(a))
print("Max of 1D Array:", np.max(a))
print("Min of 1D Array:",np.min(a))
print("Median of 1D Array:", np.median(a))
print("Standard Deviation of 1D Array:", np.std(a))