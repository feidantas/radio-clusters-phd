# -*- coding: utf-8 -*-
"""
Ruído térmico esperado × medido (AMI-LA)

Calcula o ruído térmico teórico de cada observação e compara com o rms medido nas
imagens, incluindo a faixa dinâmica.

Rodar com Python 3: python thermal_noiseAMI-LA.py

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

import numpy as np
import pylab as pl
import csv
import glob
import os

files = [
    "A119-LA-161018-out.csv",
    "A262-LA-160827-out.csv",
    "A376-LA-160525-out.csv",
    "A399-LA-160622-out.csv",
    "A569-LA-160813-out.csv",
    "A754-LA-161109-out.csv",
    "A779-LA-160429-out.csv",
    "A1314-LA-160517-out.csv",
    "A2247-LA-160429-out.csv",
]


for f in files:
    with open(
        f
    ) as csvfile:  # Change this to your csv from pybdsm- Delete the titles at the top of the csv!!!! (Source List for .... and also all the Source_id, Isl_id, ... etc.)
        readCSV = csv.reader(csvfile, delimiter=",")
        Source_ids = []
        Isl_ids = []
        RAs = []
        E_RAs = []
        Decs = []
        E_DECs = []
        Total_fluxs = []
        E_Total_fluxs = []
        Peak_fluxs = []
        E_Peak_fluxs = []
        RA_maxs = []
        E_RA_maxs = []
        DEC_maxs = []
        E_DEC_maxs = []
        Majs = []
        E_Majs = []
        Mins = []
        E_Mins = []
        PAs = []
        E_PAs = []
        Maj_img_planes = []
        E_Maj_img_planes = []
        Min_img_planes = []
        E_Min_img_planes = []
        PA_img_planes = []
        E_PA_img_planes = []
        DC_Majs = []
        E_DC_Majs = []
        DC_Mins = []
        E_DC_Mins = []
        DC_PAs = []
        E_DC_PAs = []
        DC_Maj_img_planes = []
        E_DC_Maj_img_planes = []
        DC_Min_img_planes = []
        E_DC_Min_img_planes = []
        DC_PA_img_planes = []
        E_DC_PA_img_planes = []
        Isl_Total_fluxs = []
        E_Isl_Total_fluxs = []
        Isl_rmss = []
        Isl_means = []
        Resid_Isl_rmss = []
        Resid_Isl_means = []
        S_Codes = []
        Int_times = []
        flag_fracs = []
        for row in readCSV:
            Source_id = row[0]
            Isl_id = row[1]
            RA = row[2]
            E_RA = row[3]
            Dec = row[4]
            E_DEC = row[5]
            Total_flux = row[6]
            E_Total_flux = row[7]
            Peak_flux = row[8]
            E_Peak_flux = row[9]
            RA_max = row[10]
            E_RA_max = row[11]
            DEC_max = row[12]
            E_DEC_max = row[13]
            Maj = row[14]
            E_Maj = row[15]
            Min = row[16]
            E_Min = row[17]
            PA = row[18]
            E_PA = row[19]
            Maj_img_plane = row[20]
            E_Maj_img_plane = row[21]
            Min_img_plane = row[22]
            E_Min_img_plane = row[23]
            PA_img_plane = row[24]
            E_PA_img_plane = row[25]
            DC_Maj = row[26]
            E_DC_Maj = row[27]
            DC_Min = row[28]
            E_DC_Min = row[29]
            DC_PA = row[30]
            E_DC_PA = row[31]
            DC_Maj_img_plane = row[32]
            E_DC_Maj_img_plane = row[33]
            DC_Min_img_plane = row[34]
            E_DC_Min_img_plane = row[35]
            DC_PA_img_plane = row[36]
            E_DC_PA_img_plane = row[37]
            Isl_Total_flux = row[38]
            E_Isl_Total_flux = row[39]
            Isl_rms = row[40]
            Isl_mean = row[41]
            Resid_Isl_rms = row[42]
            Resid_Isl_mean = row[43]
            S_Code = row[44]
            Int_time = row[45]
            flag_frac = row[46]

            Source_ids.append(float(Source_id))
            Isl_ids.append(float(Isl_id))
            RAs.append(float(RA))
            E_RAs.append(float(E_RA))
            Decs.append(float(Dec))
            E_DECs.append(float(E_DEC))
            Total_fluxs.append(float(Total_flux))
            E_Total_fluxs.append(float(E_Total_flux))
            Peak_fluxs.append(float(Peak_flux))
            E_Peak_fluxs.append(float(E_Peak_flux))
            RA_maxs.append(float(RA_max))
            E_RA_maxs.append(float(E_RA_max))
            DEC_maxs.append(float(DEC_max))
            E_DEC_maxs.append(float(E_DEC_max))
            Majs.append(float(Maj))
            E_Majs.append(float(E_Maj))
            Mins.append(float(Min))
            E_Mins.append(float(E_Min))
            PAs.append(float(PA))
            E_PAs.append(float(E_PA))
            Maj_img_planes.append(float(Maj_img_plane))
            E_Maj_img_planes.append(float(E_Maj_img_plane))
            Min_img_planes.append(float(Min_img_plane))
            E_Min_img_planes.append(float(E_Min_img_plane))
            PA_img_planes.append(float(PA_img_plane))
            E_PA_img_planes.append(float(E_PA_img_plane))
            DC_Majs.append(float(DC_Maj))
            E_DC_Majs.append(float(E_DC_Maj))
            DC_Mins.append(float(DC_Min))
            E_DC_Mins.append(float(E_DC_Min))
            DC_PAs.append(float(DC_PA))
            E_DC_PAs.append(float(E_DC_PA))
            DC_Maj_img_planes.append(float(DC_Maj_img_plane))
            E_DC_Maj_img_planes.append(float(E_DC_Maj_img_plane))
            DC_Min_img_planes.append(float(DC_Min_img_plane))
            E_DC_Min_img_planes.append(float(E_DC_Min_img_plane))
            DC_PA_img_planes.append(float(DC_PA_img_plane))
            E_DC_PA_img_planes.append(float(E_DC_PA_img_plane))
            Isl_Total_fluxs.append(float(Isl_Total_flux))
            E_Isl_Total_fluxs.append(float(E_Isl_Total_flux))
            Isl_rmss.append(float(Isl_rms))
            Isl_means.append(float(Isl_mean))
            Resid_Isl_rmss.append(float(Resid_Isl_rms))
            Resid_Isl_means.append(float(Resid_Isl_mean))
            S_Codes.append(S_Code)
            Int_times.append(float(Int_time))
            flag_fracs.append(float(flag_frac))

            # Dynamic Range check
            LA_Peak_max = np.max(Peak_fluxs)

            LA_rms_min = np.min(Isl_rmss)

            LA_DR = LA_Peak_max / LA_rms_min

            sigma_DR = LA_Peak_max / LA_DR

            # print LA_rms_min
            print(
                "Flux Density=", LA_Peak_max, "rms=", LA_rms_min, "Dynamic Range=", LA_DR
            )  # "DR noise = ", sigma_DR,"Jy/beam"

    D = 12.8  # Antenna Diameter [m]
    Eff = 0.67  # Efficiency Antenna
    k = 1.3806488 * 10 ** (-23)  # Boltzmann constant
    T_sys = 30  # System temperature [K]
    A_eff = np.pi * (D / 2) ** 2  # Antenna Effective Area [m2]
    N = 8  # Number of antennas
    Delta_nu = 4.8 * 10**9  # Bandwidth [Hz]
    tau = np.max(Int_times)  # Total Integration time [s]
    flag = np.max(flag_fracs) / 100  # % flagged

    sigma_th1 = (
        (np.sqrt(2) * k * T_sys)
        / (Eff * A_eff * np.sqrt(N * (N - 1) * tau * (1 - flag) * Delta_nu))
    ) * 10 ** (26)

    # sigma_th2 = ((2*k*T_sys)/(A_eff*(np.sqrt(N*(N-1)*Delta_nu*tau*(1-flag)))))*10**(26)

    # print "Thermal noise:",sigma_th1,"Jy/beam"#,"or", sigma_th2,"Jy/beam"

    a = np.array([LA_rms_min])
    b = np.array([sigma_th1])

    A, B = [], []

    for i in range(len(a)):

        A.append(a[i])

    for j in range(len(b)):

        B.append(b[j])

        print("AMI-LA", "Measured rms:", A, "Expected rms:", B)

    pl.subplot(111)
    pl.title("AMI-LA Measured x Expected Noise")
    pl.xlabel(r"$\sigma_{rms}$ [Jy/beam]", fontsize=12)
    pl.ylabel(r"$\sigma_{th}$ [Jy/beam]", fontsize=12)
    pl.plot(A, B, c="blue", marker="o")
pl.show()  # should be outside the loop
