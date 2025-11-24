from fitting_functions import *
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.stats import norm
data = np.loadtxt("tips.csv", delimiter=",", dtype=str)
x = data[1:,0].astype(np.float32)
y = data[1:,1].astype(np.float32)
y1= (y/x)*100

params, params_cov = scipy.optimize.curve_fit(linear, x, y)
slope = params[0]
intercept = params[1]
slope = round(slope, 3)
intercept = round(intercept, 3)

params, params_cov = scipy.optimize.curve_fit(linear, x, y1)
slopey = params[0]
intercepty = params[1]
slopey = round(slopey, 3)
intercepty = round(intercepty, 3)


print_equation(slope, intercept, "Bill total", "tip per Bill total")#The equation of the line is: y = 0.182 tip per Bill total/Bill total x + -0.292 tip per Bill total

plt.figure()
plt.scatter(x, y, label='Data')
plt.plot(x, linear(x, slope, intercept),label='Linear Fit') 
plt.legend(loc='best')
plt.xlabel("Bills ($)") 
plt.ylabel("Tips ($)")  


printing_equation(slopey,intercepty,"Bill Total","% of tip money from Bill Total")#The equation of the line is: y = 0.049 % of tip money from Bill Total/Bill Total x + 15.508% of tip money from Bill Total


plt.figure()
plt.scatter(x, y1, label='Data')
plt.plot(x, linear(x, slopey, intercepty),label='Linear Fit') 
plt.legend(loc='best')
plt.xlabel("Bills ($)") 
plt.ylabel("PctTip(%)")  
plt.show()



