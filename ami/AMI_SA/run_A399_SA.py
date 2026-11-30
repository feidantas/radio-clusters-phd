# -*- coding: utf-8 -*-
"""
Roteiro da redução do AMI-SA para o A399

Chama em sequência load_data, flag_data, calibrate_data, image_data, flagging de RFI e
subtração.

Rodar dentro do CASA: casa -c run_A399_SA.py  (ou, no shell do CASA, exec(open('run_A399_SA.py').read())).

Parte do doutorado de Fernando E. Dantas dos Santos (JBCA, University of Manchester, 2014–2018).
"""

from __future__ import print_function  # compatível com CASA 5 (Python 2) e CASA 6 (Python 3)

import os, sys
from timeit import default_timer as timer

runclean = False

begin = timer()

# if runclean:
# os.system('rm -rf ../DATA/*  \n')
# os.system('rm -rf ../CALIBRATION/*  \n')

# exec(open('load_data.py').read())
# exec(open('flag_data.py').read())
# exec(open('calibrate_data.py').read())
# exec(open('image_data.py').read())
# os.system('mv ../../../CLARKE_LA/160912/SCRIPTS/*.cl  ../DATA/  \n')
# exec(open('AMI_flag_2.py').read())
exec(compile(open("AMI_subtraction.py", "rb").read(), "AMI_subtraction.py", "exec"))


os.system("rm -rf casa*.log \n")
os.system("rm -rf ipython*.log \n")
os.system("rm -rf *.last \n")

end = timer()

print("Full script took ", end - begin, " sec")
