#random scatter point generator cuz like lol its difficult to get 4 million (x,y) data points

import numpy as np
import numba
import math 
import pandas as pd

# first generate a bunch of random x points, based on those x points we will generate y points, but we will add random noise which is both psoitive and negative
#n =  number of points we want to generate 
#m = the gradient of the lobf we want
#c = the intercept we want

@numba.njit(fastmath=True)

def gnrt(n,m,c,noise):
    xperf = np.random.uniform(-10,10,size = n) #generation of n number of random points between -10 and 10
    yperf = m*(xperf) +c
    error = np.random.normal(0,noise,n)
    theta = math.atan(m) 
    xrand = xperf + (math.sin(theta))*error
    yrand = yperf + (math.cos(theta))*error
    return(xrand,yrand)

xrand , yrand =  gnrt(12_000_000, 2.4 , 8 , 0.5)

df = pd.DataFrame({
    "x": xrand, 
    "y": yrand 
})

df.to_csv("gnrt1.csv", index =  False)





