import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS
import matplotlib.ticker as ticker

conoturHDU= fits.open('/Users/mbcxqfd2/Downloads/A222-A223/RM_synt/A222-A223-selfcal_2axes.fits')[0] # stokes I image
contourwcs = WCS(conoturHDU.header)

PHDU=fits.open('/Users/mbcxqfd2/Downloads/A222-A223/RM_synt/outputflux_2axes.fits')[0] # outputflux.fits
#PHDU=fits.open('../Polarisation/PI_fixed_mJ.fits')[0]
Pwcs=WCS(PHDU.header)

ax1=plt.subplot(111,projection=Pwcs)
im=ax1.imshow(PHDU.data[973:1060,982:1069],origin='lower',cmap='Greys',vmin=0.0007, vmax=0.005)
ax1.contour(conoturHDU.data[973:1060,982:1069], transform=ax1.get_transform(contourwcs),levels=[0.003, 0.005, 0.01, 0.02, 0.03], colors='Crimson',linewidth=0.1)
#plt.colorbar(im)


# Color bar:
def fmt(x, pos):
    
    a, b = '{:.1e}'.format(x).split('e')
    b = int(b)
    return r'${}$'.format(a)


cbar=plt.colorbar(im,format=ticker.FuncFormatter(fmt))
cbar.ax.set_ylabel(r'mJy/beam')



#ax1.set_ylim(992,1060)
#ax1.set_xlim(973,1043)
lon = ax1.coords[0]
lat = ax1.coords[1]
lon.set_major_formatter('hh:mm')
lat.set_major_formatter('dd:mm')
lon.set_axislabel('RA J2000')
lat.set_axislabel('Dec J2000')
#plt.savefig('polarisation.png')
plt.savefig('polarisation.png',dpi=200, facecolor='w', edgecolor='w',orientation='portrait', papertype=None, format=None,transparent=False, bbox_inches='tight', pad_inches=0.1,frameon=None)

plt.show()
