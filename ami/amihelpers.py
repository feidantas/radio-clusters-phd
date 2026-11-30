# -*- coding: utf-8 -*-
"""
Funções auxiliares para dados do AMI no CASA

fixscan (cria números de scan a partir das mudanças de fonte), conjugate e plotcal_ami.

Módulo para o CASA (usa taskinit/tasks do CASA 4).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from taskinit import *
from tasks import *
import shutil
import os
import numpy as np
import pylab as pl

# ------------------------------------------------------------------------


def fixscan(vis, outputvis=""):
    """
    Input Parameters
    vis        -- Name of the input visibility set

    outputvis  -- Name of the output visibility set, default: same as vis

    Examples:

    fixscan('A1914-150602.ms')
          generates new scan numbers for each visit to each field during
          the observation, helpful for controlling calibration operations.

    fixscan('A1914-150602.ms','A1914-fixed.ms')
          makes a new MS from the original, with unique scan numbers for
          each visit to each field (source/calibrator).

    Code adapted from smaImportFix.py 2015-06-16.
    SAO Submillimeter Array, https://www.cfa.harvard.edu/sma/casa/
    Last modified for by djt on 2015-06-16.

    """
    casalog.origin("fixscan")
    retval = True
    try:
        if vis == outputvis or outputvis == "":
            casalog.post("Will overwrite original MS ...", "NORMAL")
            outputvis = vis
        else:
            casalog.post("Copying original MS to outputvis ...", "NORMAL")
            shutil.rmtree(outputvis, ignore_errors=True)
            shutil.copytree(vis, outputvis)

        # Get local copy of tools
        tbt, myms = gentools(["tb", "ms"])

        # Make scan numbers from source changes
        scanNumber = 0
        lastField = -1
        tbt.open(outputvis, nomodify=False)
        fields = tbt.getcol("FIELD_ID")
        casalog.post("Generating scan numbers from source changes", "NORMAL")
        oldScanNo = tbt.getcol("SCAN_NUMBER")
        newScanNo = oldScanNo.copy()
        for i in range(len(newScanNo)):
            if fields[i] != lastField:
                scanNumber += 1
                lastField = fields[i]
            newScanNo[i] = scanNumber
        tbt.putcol("SCAN_NUMBER", newScanNo)
        tbt.unlock()
        tbt.close()
        casalog.post("Last scan number = '%d' " % (scanNumber), "NORMAL")

        # Write history to output MS
        try:
            param_names = fixscan.__code__.co_varnames[: fixscan.__code__.co_argcount]
            param_vals = [eval(p) for p in param_names]
            retval &= write_history(myms, outputvis, "fixscan", param_names, param_vals, casalog)
        except Exception as instance:
            casalog.post("*** Error '%s' updating HISTORY" % (instance), "WARN")

    except Exception as instance:
        casalog.post("*** Error '%s' " % (instance), "SEVERE")
        retval = False

    return retval


# ------------------------------------------------------------------------


def conjugate(vis, outputvis=""):
    """
    Input Parameters
    vis        -- Name of the input visibility set

    outputvis  -- Name of the output visibility set, default: same as vis

    Examples:

    conjugate('A1914-150602.ms')
          conjugates the visibility data - makes sky coordinates correct

    conjugate('A1914-150602.ms','A1914-conj.ms')
          makes a new MS from the original, with conjugated visibility data

    Last modified by ams on 2015-09-15.

    """

    casalog.origin("conjugate")
    retval = True
    try:
        if vis == outputvis or outputvis == "":
            casalog.post("Will overwrite original MS ...", "NORMAL")
            outputvis = vis
        else:
            casalog.post("Copying original MS to outputvis ...", "NORMAL")
            shutil.rmtree(outputvis, ignore_errors=True)
            shutil.copytree(vis, outputvis)

        # Get local copy of tools
        tbt, myms = gentools(["tb", "ms"])

        tbt.open(outputvis, nomodify=False)
        data = tbt.getcol("DATA")
        data = np.conjugate(data)
        tbt.putcol("DATA", data)
        tbt.flush()
        tbt.unlock()
        tbt.close()
        print("Complex conjugate of data output to " + outputvis)

        # Write history to output MS
        try:
            param_names = conjugate.__code__.co_varnames[: conjugate.__code__.co_argcount]
            param_vals = [eval(p) for p in param_names]
            retval &= write_history(myms, outputvis, "conjugate", param_names, param_vals, casalog)
        except Exception as instance:
            casalog.post("*** Error '%s' updating HISTORY" % (instance), "WARN")

    except Exception as instance:
        casalog.post("*** Error '%s' " % (instance), "SEVERE")
        retval = False

    return retval


# ------------------------------------------------------------------------


def plotcal_ami(caltable):

    tb.open(caltable)
    cols = tb.colnames()
    print(cols)
    sol = tb.getcol("CPARAM")
    print(sol.shape)

    chans = np.arange(0, 2048, 1)
    y1 = np.abs(sol[0, :, 0])
    y2 = np.abs(sol[1, :, 0])

    print(chans.shape, y1.shape)

    pl.subplot(121)
    pl.scatter(chans, y1, c="r")
    pl.scatter(chans, y2, c="b")["taskname"] = task

    pl.show()

    return
