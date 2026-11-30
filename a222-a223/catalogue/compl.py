#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Completeza do catálogo e contagens diferenciais

Usa o mapa de rms para calcular a área efetiva em função do fluxo e corrigir as
contagens.

Rodar com Python 3: python compl.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import sys
import numpy as np

import pylab as pl
import scipy.optimize as so

import scipy.integrate as integrate
from astropy.io import fits as pyfits

# The input file should have 15 columns:

infile1 = "A222-A223_catlog_ascii.txt"
infile2 = "ac_graph.txt"
infile3 = "super_class.txt"

# We will use a standard routine called "loadtxt" from the numpy library:
# RA, E_RA, DEC, E_DEC, Total_Flux, E_Total_flux

data1 = np.loadtxt(
    infile1,
    delimiter=None,
    dtype=float,
    usecols=(0, 2, 3, 4, 5, 6, 7, 8, 9, 38, 39, 40, 41, 42, 43),
)
data2 = np.loadtxt(infile2, delimiter=None, dtype=float, usecols=(0, 1, 2))

cat__flux = data2[:, 0]
cat__area = data2[:, 2]

min_cat_flux = np.min(cat__flux)
max_cat_flux = np.max(cat__flux)

print(" Min catflux", min_cat_flux)
print(" Max catflux", max_cat_flux)


data3 = np.loadtxt(infile3, delimiter=None, dtype=float, usecols=(0, 1, 2))


# print data1

# We can extract each of the different columns:
src_id = data1[:, 0]
ra1 = data1[:, 1]  # degrees
ra1_err = data1[:, 2]  # degrees
dec1 = data1[:, 2]  # degrees
dec1_err = data1[:, 4]  # degrees
ST = data1[:, 5]  # Total_Flux
ST_e = data1[:, 6]  # E_Total_Flux real
S_peak = data1[:, 7]  # Peak_Flux measured
E_peak = data1[:, 8]  # Peak_Flux_error
Isl_Total_flux = data1[:, 9]
E_Isl_Total_flux = data1[:, 10]
rms = data1[:, 11]  # Isl_rms
rms_mean = data1[:, 12]  # Isl_mean
Resid_Isl_rms = data1[:, 13]
Resid_Isl_mean = data1[:, 14]
# print ra1, dec

rms_min = np.min(rms)
rms_max = np.max(rms)

# print rms_min,rms_max


S_c = data3[:, 0] * 10 ** (-3)
dN_eu = data3[:, 1]  # Super-Class dN/dS**2.5
dN_eu_err = data3[:, 2]

"""
# Calculation for the values of Flux density, which fits better to number of 10 sources in EVLA P-band.
# X is the flux density

#We define the function of Flux Density as:
x2 = lambda x : x**(-2.5)*10**(3.192 - 0.223*np.log10(x) - 0.846*np.log10(x)**2 - 0.261*np.log10(x)**3 - 0.024*np.log10(x)**4)

# define the size of the PSF:
EVLA_PSF = 0.000365016221 # in radians [75.29 arcsec]

# define the solid angle of the PSF:
d_omega = np.pi * ( EVLA_PSF/2)**2  # in steradians
print " EVLA PSF solid angle (sr beam^-1):", d_omega, "sr"

# Find confusion limit
# set confusion at 10 beams per source:
limit  = 0.1
for Smin in np.arange(0.0001,0.01,0.00001):
    
    
    
    x1 = integrate.quad(x2,Smin,np.inf)
    
    bp_src = x1[0]*d_omega
    
    if bp_src <= limit:
        
        print "Confusion limit (10 src/beam): ",Smin
        break


# This is your image area, in steradians
# For mine I calculated this as number of unblanked pixels x pixel size in arcsec,
# then convert to sr. PyBDSM prints out the number of unblanked pixels in your image
# when you process

area =   4194304 * 3.0**2. / 2048.**2. * (np.pi/180)**2 # in sr

print"Total image area (steradians):", area


# Setting bins. The changes were done according to range of flux density in the taget field.
# Generally, go with a width of 0.2dex ( 10^0.1) and the shuffle.
# Then, we need to maintain at least 9 src/bin.

#Range of flux density:
S_max = np.max(ST)
S_min = np.min(ST)

print "Minimum and Maximum Flux Density:", S_min,"-", S_max

"""


# Resolved Sources
ratio_1 = S_peak / rms  # x axis  Si/Sp

ratio_2 = ST / S_peak  # y axis Sp/rms_Local

ratio2_err = ST_e / E_peak


print(ratio_1, ratio_2)


# We want to fit a function to these data.
# First we need to define the function that we want to fit
fit_func4 = lambda x, a, b: 1 / (a ** (np.exp(-x * b)))


# To fit this function we can use many different routines from
# the numpy or scipy libraries.
# In this example we will use a least-squares fit.
# We can make an initial guess at the parameters for our model:
p0 = np.array([0.5, 0.5])

# Now we need to call the fitting routine from the scipy library:
p4, pcov = so.curve_fit(fit_func4, ratio_1, ratio_2, p0=p0, sigma=ratio2_err)

print("The fitted parameters are:", p4)

# We can then plot these data using the pylab library:
pl.subplot(111)
pl.ylabel("$S_i/S_p$ ", fontsize=12)
pl.xlabel(r"$S_p/ \sigma_L$", fontsize=12)
pl.scatter(ratio_1, ratio_2, c="grey", marker="o", alpha=1.0)


# fitted_data = fit_func4(ratio_1,p4[0],p4[1])
# pl.scatter(ratio_1,fitted_data,c='blue',marker='o')

S_fit4 = 10 ** np.linspace(5, 0, 1000)
fitted_data4 = fit_func4(S_fit4, p4[0], p4[1])
pl.plot(S_fit4, fitted_data4, c="red", linestyle="--", alpha=1.0)
# pl.fill_between(S_fit4,0, interpolate=True, color='grey',alpha = 0.2)


pl.axhline(y=1, color="blue", linestyle="-.", alpha=1.0)
pl.xlim(5, 1e3)
pl.ylim(1e-1, 1e1)
pl.loglog()
pl.show()


r"""

# Flux bin calculation
# We should keep at least 9 src per bin.


bins_dist = np.linspace(S_min,S_max+0.01, 300)

dexbins = np.array([0.004402, 0.0066762909699, 0.0089505819398, 0.0112248729097, 0.0134991638796, 0.0157734548495, 0.0180477458194, 0.0203220367893, 0.0225963277592, 0.0248706187291, 0.027144909699, 0.0316934916388, 0.0362420735786, 0.0407906555184, 0.0544364013378,0.0976479297659, 0.684415])



print "Bins Array:", dexbins

#print sorted(ST)

print "Number of given bins:", len(dexbins)

rms_map = 'A222_A223_rms_map.fits'
nsrc = len(ST)
print "Number of sources:", nsrc

## Derive image area correction factor on a *per source* basis
# Firstly, get image sensitivity from your rms map (output this from pybdsm)
img_sens = pyfits.getdata(rms_map)

# This next step takes care of np.nan values
img_sens_pix = img_sens[np.isfinite(img_sens)]
totsize = img_sens_pix.shape[0]
#print "Total size (pixels):", totsize
# Find number of pixels where source would be detected, where intflux
# is the flux density of your sources
npix = np.zeros(len(ST))
for z in range(nsrc):
    npix[z] = len(img_sens_pix[ST[z] >= 5.*img_sens_pix])


# This gets your area correction factor (ACF) per source
area_fac = npix/totsize

#print "Area Factor:", area_fac



# The previous steps of getting the image data and deriving the ACF can take a
# while, so save the result so you can simply read it in again if you need to
# re-do the process.
np.savetxt('acf.txt', np.c_[ST, npix, area_fac])

data_extracted = np.loadtxt('acf.txt', delimiter=None, dtype=float, usecols = (0,1,2))

catflux = data_extracted[:,0]
catpix = data_extracted[:,1]
catarea = data_extracted[:,2]


# Order points by their x-value
indexs_to_order_byx = cat__flux.argsort()
indexs_to_order_byy = cat__area.argsort()
x_ordered = cat__flux[indexs_to_order_byx]
y_ordered = cat__area[indexs_to_order_byy]





# We can then plot these data using the pylab library:
pl.subplot(111)
pl.xlabel("S_obs [Jy]",fontsize=12)
pl.ylabel("frac_A [steradians]",fontsize=12)
pl.scatter(x_ordered, y_ordered,c='r',marker='o')
pl.xlim([10**(-2.5),10**0])
pl.plot(x_ordered, y_ordered, c='black', linestyle='--')
#pl.title("Fraction Area x Observed Flux Density",fontsize=20)
pl.xscale('log')
pl.show()






# Now we can derive the differential source counts. Just make sure you're
# working with your integrated flux densities in Jy.
counts_cor = np.zeros(len(dexbins)-1)
#print counts_cor
euc_cnts = np.zeros(len(dexbins)-1)
#print euc_cnts
bin_fluxes = np.zeros(len(dexbins)-1)
#print bin_fluxes

count_bins = dexbins
area_fac = catarea



# Derive the differential source counts
src_cnts = np.zeros([dexbins.size-1,15])
#print src_cnts.shape
#print src_cnts
for i in range(len(catflux)):
    
    k = count_bins.searchsorted(catflux[i], side='right')-1
    #print k, catflux[i]
    
    src_cnts[k,3] += 1
    
    #print src_cnts[k,3]
    
    src_cnts[k,4] += 1./area_fac[i]

#print src_cnts[k,4]

count_bins_width = np.zeros(len(count_bins)-1)
for i in range(len(count_bins_width)):
    count_bins_width[i] = count_bins[i+1] - count_bins[i]
#print count_bins_width[i]

# This process will output a multi-dimensional array. For each bin, you'll get
# the following as the second index:
#   0 - S_bottom
#   1 - S_upper
#   2 - S_geometric-mean
#   3 - N_raw
#   4 - N_area-corrected
#   5 - dN/dS          <- differential source counts
#   6 - unc. in dN/dS  < -
#   7 - dN/dS.S**2.5   <- Euclidean-normalised differential source counts
#   8 - unc. in dN/dS.S**2.5
#   9 - Polynomial Bias correction <- PoLyN1_cnts
#  10 _ unc. in PoLyN1_cnts
#  11 _ Polynomial Bias correction <- PoLyN2_cnts
#  12 _ unc. in PoLyN2_cnts
#  13 - Resolution Bias Correction <- LogN_cnts
#  14 _ unc. in LogN_cnts


S_norm, Eu_deriv, Eu_err,raw_err, S_Diff, PolyN1_cnts,PolyN1_err,PolyN2_cnts,PolyN2_err, LogN_cnts,LogN_err = [],[],[],[],[],[],[],[],[],[],[]
for j in range(len(count_bins)-1):
    src_cnts[j,0] = count_bins[j]
    src_cnts[j,1] = count_bins[j+1]
    src_cnts[j,2] = np.sqrt(count_bins[j]*count_bins[j+1])
    
    src_cnts[j,5] = src_cnts[j,4] / (count_bins[j+1]-count_bins[j]) / area
    src_cnts[j,6] = (np.sqrt(src_cnts[j,3]) / (count_bins[j+1]-count_bins[j]))/ area
    src_cnts[j,7] = src_cnts[j,5] * src_cnts[j,2]**2.5
    src_cnts[j,8] = np.sqrt(src_cnts[j,4]) / (count_bins[j+1]-count_bins[j]) / area * src_cnts[j,2]**2.5
    src_cnts[j,9] = 10**( 3.192 - 0.223*(np.log10(src_cnts[j,2])) - 0.846*(np.log10(src_cnts[j,2]))**2 - 0.261*(np.log10(src_cnts[j,2]))**3 - 0.024*(np.log10(src_cnts[j,2]))**4)
    src_cnts[j,10] =np.sqrt(((10**( 3.192 - 0.223*(np.log10(src_cnts[j,2])) - 0.846*(np.log10(src_cnts[j,2]))**2 - 0.261*(np.log10(src_cnts[j,2]))**3 - 0.024*(np.log10(src_cnts[j,2]))**4))**2)/(17 -4))
    src_cnts[j,11] = 3.192 - 0.223*(np.log10(src_cnts[j,2])) - 0.846*(np.log10(src_cnts[j,2]))**2 - 0.261*(np.log10(src_cnts[j,2]))**3 - 0.024*(np.log10(src_cnts[j,2]))**4
    src_cnts[j,12] = np.sqrt(3.192 - 0.223*(np.log10(src_cnts[j,2])) - 0.846*(np.log10(src_cnts[j,2]))**2 - 0.261*(np.log10(src_cnts[j,2]))**3 - 0.024*(np.log10(src_cnts[j,2]))**4)/(17-4)
    src_cnts[j,13] = np.log10(src_cnts[j,7])
    src_cnts[j,14] = np.log10(src_cnts[j,8])
    
    print "$",src_cnts[j,0],"$","-", "$",src_cnts[j,1],"$","&","$", src_cnts[j,2],"$","&","$",src_cnts[j,3],"$","&","$",src_cnts[j,4],"$","&","$", src_cnts[j,5],"$","\pm","$",src_cnts[j,6],"$","&","$", src_cnts[j,7],"\pm", src_cnts[j,8],"$","&","$", src_cnts[j,9],"\pm", src_cnts[j,10],"$","$", src_cnts[j,11],"\pm", src_cnts[j,12],"$","$", src_cnts[j,13],"\pm", src_cnts[j,14],"$"
    
    S_norm.append(src_cnts[j,2])
    S_Diff.append(src_cnts[j,5])
    raw_err.append(src_cnts[j,6])
    Eu_deriv.append(src_cnts[j,7])
    Eu_err.append(src_cnts[j,8])
    PolyN1_cnts.append(src_cnts[j,9])
    PolyN1_err.append(src_cnts[j,10])
    PolyN2_cnts.append(src_cnts[j,11])
    PolyN2_err.append(src_cnts[j,12])
    LogN_cnts.append(src_cnts[j,13])
    LogN_err.append(src_cnts[j,14])

# We want to fit a function to these data.
# First we need to define the function that we want to fit
fit_func1 = lambda x, a, b: a*(x)**b
fit_func2 = lambda x, a, b: a*(x)**b
fit_func3 = lambda x, a, b: a*(x)**b



# To fit this function we can use many different routines from
# the numpy or scipy libraries.
# In this example we will use a least-squares fit.
# We can make an initial guess at the parameters for our model:
p0=np.array([0.5,0.5])
popt=np.array([10**(-3),10**(0)])
# Now we need to call the fitting routine from the scipy library:
p1, pcov = so.curve_fit(fit_func1, S_norm[1:], Eu_deriv[1:], p0=p0, sigma=Eu_err[1:])
p2, pcov = so.curve_fit(fit_func2, S_norm[2:], S_Diff[2:], p0=p0, sigma=raw_err[2:])
p3, pcov = so.curve_fit(fit_func3, S_norm, PolyN1_cnts, p0=p0, sigma= PolyN1_err)

print "The fitted parameters are:", p1, p2, p3

# In order to compare to the static Euclidean counts and fit into the cosmological evolution, the differential source counts is evaluated.
# Now we can plot them over our data for  differential source counts log-log with errors:
ax = pl.subplot(111)
pl.xlabel("368 MHz Flux Density [Jy]",fontsize=12)
pl.ylabel("dN/dS [$Jy^{-1} sr^{-1}$]",fontsize=12)
pl.errorbar(S_norm, S_Diff, yerr=raw_err, c='r', linestyle = "")
pl.scatter(S_norm, S_Diff,c='r',marker='o')
S_fit = 10**np.linspace(-3,0,5000)
fitted_data = fit_func2(S_fit,p2[0],p2[1])
pl.plot(S_fit, fitted_data, c='black', linestyle='--')
pl.xlim(1e-3,1)
pl.ylim(1e3,1e9)
pl.loglog()
pl.show()




# Now we can plot them over our data for Euclidean-normalised differential source counts log-log with errors:
ax = pl.subplot(111)
pl.xlabel("368 MHz Flux Density [Jy]",fontsize=12)
pl.ylabel("dN/dS.$S^{2.5}$ [$Jy^{1.5} sr^{-1}$]",fontsize=12)
pl.errorbar(S_norm, Eu_deriv, yerr=Eu_err, c='r', linestyle = "")
pl.scatter(S_norm, Eu_deriv,c='r', edgecolor='r', marker='o',label= "EVLA A222-A223 at 368 MHz " )
S_fit = 10**np.linspace(-3,0,5000)
fitted_data = fit_func1(S_fit,p1[0],p1[1])
pl.plot(S_fit, fitted_data, c='black', linestyle='--')

#pl.errorbar(S_norm, PolyN1_cnts, yerr=PolyN1_err, c='blue', linestyle = "")
#pl.scatter(S_norm, PolyN1_cnts,c='blue', edgecolor='blue', marker='^',label="Polynomial")
S_fit = 10**np.linspace(-3,0)
fitted_data = fit_func3(S_fit,p3[0],p3[1])
pl.plot(S_fit, fitted_data, c='black', linestyle='-.')


pl.errorbar(S_c, dN_eu, yerr= dN_eu_err, c='black',linestyle = "")
pl.scatter(S_c, dN_eu, c='black', edgecolor = 'black', marker='s', label="GMRT Super-Class at 325 MHz")


pl.loglog()
pl.xlim(1e-3,1)
pl.ylim(1,1e4)
pl.legend(loc = 'upper left')
pl.show()

"""
