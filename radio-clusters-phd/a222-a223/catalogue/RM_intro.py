)#!/usr/bin/env python

import sys
import numpy as np
import pylab as pl
import scipy.optimize as so

nchan = 128.

##############################################################################################################
# For P-Band range:

c = 3 * 1.E8 # light speed

nu_max = 471 * 1.E6 # Maximum frequency
nu_min = 231 * 1.E6 # Minimum frequency


lamb_max = c/nu_min # Maximum wavelengh

lamb_min = c/nu_max   # Minimum wavelengh

delta_nu = (nu_max - nu_min)/nchan

nu_last = nu_max - delta_nu

lam_last = c/nu_last

delta_lam_sq = np.abs(lamb_min**2 - lam_last**2)

#

sigma_lamb = 32 # channel width in wavelengh

sigma_Phi = (2*np.sqrt(3))/(lamb_max**2 -lamb_min**2) # Resolution: width wavelengh distribution---> FWHM of the main peak of the RMTF (Rotation Measure Transfer Function)


max_scale = np.pi/(lamb_min**2) #


Phi_max = np.sqrt(3)/(delta_lam_sq) # Faraday Depth absolute value


print "\sigma \phi:", sigma_Phi

print "Max-scale:", max_scale

print "||\Phi_{max}||:", Phi_max


##############################################################################################################


