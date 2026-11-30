#!/usr/bin/env python
# coding: utf-8
"""
Mapas de intensidade total

Imagens FITS com coordenadas do céu (WCS) salvas em PDF.

Rodar com Python 3: python TOTAL_INTENSITY_PLOT.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

# In[161]:


import aplpy
import numpy as np
import matplotlib.pyplot as plt

from astropy.wcs import WCS
from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename

# In[162]:


filename = get_pkg_data_filename("W5a.fits")


# In[163]:


hdu = fits.open(filename)[0]


# In[164]:


wcs = WCS(hdu.header)


# In[167]:


plt.subplot(projection=wcs)
plt.imshow(hdu.data, vmin=-0.0019124629072, vmax=0.009635912762193, origin="lower", cmap="rainbow")
plt.xlabel("Right Ascension (J2000)")
plt.ylabel("Declination (J2000)")
plt.colorbar(aspect=40)
plt.savefig("W5.pdf", bbox_inches="tight")


# In[169]:


gc = aplpy.FITSFigure("W1a.fits")
gc.show_colorscale(cmap="rainbow", vmin=-0.0019124629072, vmax=0.0069635912762193)
gc.show_colorbar(width=0.15, pad=0.2)
gc.tick_labels.set_font(size="small")
# gc.set_theme('pretty')
gc.colorbar.set_axis_label_text("Surface Brightness (Jy/beam)")
gc.set_tick_labels_font(size="small")
gc.savefig("W1.pdf")


# In[ ]:
