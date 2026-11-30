# -*- coding: utf-8 -*-
"""
Espectros de Faraday das fontes A, B e C

Rodar com Python 3: python plot_full_fs_spectrum.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import os
import matplotlib as mpl

# matplotlib.use('TkAgg')


from astropy.io import fits
import pyparsing

# import pyregion

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.gridspec as gridspec
from astropy.io import fits
from astropy import wcs
from astropy import units as u
from astropy.coordinates import SkyCoord

# import pyfits
# import pywcsgrid2
from matplotlib.patches import ConnectionPatch
from astropy.wcs import WCS
from mpl_toolkits.axes_grid1 import make_axes_locatable
from matplotlib.ticker import MultipleLocator
import matplotlib.patches as mpatches

DATA_DIR = "."  # folder with the RM-synthesis FITS files

# plot source B Faraday spectrum
knot_pixelx = 1023
knot_pixely = 1008


clean_hdulist = fits.open(os.path.join(DATA_DIR, "RMoutput_di_p.fits"))
clean_scidata = clean_hdulist[0].data
clean_knot_spectrum = clean_scidata[:, knot_pixely, knot_pixelx] * 1000.0
clean_z = np.linspace(-100.0, 100.0, 2000)

ax1 = plt.subplot(111)
ax1.plot(clean_z, clean_knot_spectrum, color="black", linewidth=1.0)
ax1.set_xlabel(r"$\phi$")
ax1.set_ylabel("mJy/beam/rmsf")
ax1.yaxis.set_label_position("left")
ax1.set_xlim(-100, 100)
# ax1.set_ylim(-0.7,10.)

# ax1.set_title('Faraday spectrum of polarised region in NGC 6251')
plt.savefig("full_FS_sourceB.pdf")
plt.show()

######################################################################################

# plot source A FS
knot_pixelx = 1018
knot_pixely = 1027


clean_hdulist = fits.open(os.path.join(DATA_DIR, "RMoutput_di_p.fits"))
clean_scidata = clean_hdulist[0].data
clean_knot_spectrum = clean_scidata[:, knot_pixely, knot_pixelx] * 1000.0
clean_z = np.linspace(-100.0, 100.0, 2000)

ax1 = plt.subplot(111)
ax1.plot(clean_z, clean_knot_spectrum, color="black", linewidth=1.0)
ax1.set_xlabel(r"$\phi$")
ax1.set_ylabel("mJy/beam/rmsf")
ax1.yaxis.set_label_position("left")
ax1.set_xlim(-100, 100)
# ax1.set_ylim(-0.7,10.)

# ax1.set_title('Faraday spectrum of polarised region in NGC 6251')
plt.savefig("full_FS_sourceA.pdf")
plt.show()


######################################################################################

# plot source A FS
knot_pixelx = 1014
knot_pixely = 1030


clean_hdulist = fits.open(os.path.join(DATA_DIR, "RMoutput_di_p.fits"))
clean_scidata = clean_hdulist[0].data
clean_knot_spectrum = clean_scidata[:, knot_pixely, knot_pixelx] * 1000.0
clean_z = np.linspace(-100.0, 100.0, 2000)

ax1 = plt.subplot(111)
ax1.plot(clean_z, clean_knot_spectrum, color="black", linewidth=1.0)
ax1.set_xlabel(r"$\phi$")
ax1.set_ylabel("mJy/beam/rmsf")
ax1.yaxis.set_label_position("left")
ax1.set_xlim(-100, 100)
# ax1.set_ylim(-0.7,10.)

# ax1.set_title('Faraday spectrum of polarised region in NGC 6251')
plt.savefig("full_FS_sourceC.pdf")
plt.show()
