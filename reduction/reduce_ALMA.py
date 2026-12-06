import os
import sys
import numpy as np
from casatools import msmetadata
from pathlib import Path
import glob
sys.path.append('../')
from targets_dict import targ as td
execfile('reduction_tools.py')



# User specifies band, program ID, and channel binning factor
band = 'B4h'
prog = '2025.1.00321.S'
chbin = 128         # bandwidth-smearing for ALMA B3 to B10 is negligible for
                    # the purposes of this program; this is full-SPW averaging



# -------------------------------------

# I/O paths
pipe_dir = '/data/sandrews/VLA_LP/data/ALMA/' + prog + '/'
proc_dir = '/d4/asha1/dust-spectra/DR/ALMA/' + prog + '/'
if not os.path.exists(proc_dir):
    os.mkdir(proc_dir)


# retrieve ALMA path information for each EB in this band
EB, sg, gous, mous = np.loadtxt('files_ALMA_' + band + '.txt', dtype=str).T
EB = [band + '_' + x + '/' for x in EB]


# get the list of ALMA labels from the target dictionary
_ = [(k, td[k]['alabel']) for k in td.keys()]
src, albls = map(list, zip(*_))



### loop over EBs
for i in range(len(EB)):

    print(f"----------------------------\nReducing data for execution {EB[i]}")


    # identify the ms files for this EB
    pipe_path = pipe_dir + sg[i] + gous[i] + mous[i] + 'calibrated_final/' + \
                'measurement_sets/'
    ms = [pipe_path + f.name for f in Path(pipe_path).glob('uid*.ms')]


    # assign the ms filename, or if multiple ms files, concatenate them
    if len(ms) == 0:
        print('***Cannot find a measurement set file.  Exiting.***')
        sys.exit()

    elif len(ms) == 1:
        msfile = ms[0]

    else:
        os.system('rm -rf ' + pipe_path + 'combined.ms')
        concat(vis=ms, concatvis=pipe_path + 'combined.ms', copypointing=False,
               freqtol='50Hz', dirtol='0.1arcsec')
        msfile = pipe_path + 'combined.ms'
        
        
    # get a list of the fields in the pipelined datafile
    msmd = msmetadata()
    msmd.open(msfile)
    fieldnames = msmd.fieldnames()
    msmd.close()


    # parse into target names (for output) and field names (for access)
    tfields = [item for item in fieldnames if item in albls]
    ix = [item for item, x in enumerate(albls) if x in tfields]
    targs = [src[item] for item in ix]
    targ_fields = [albls[item] for item in ix]
    field_str = ', '.join(str(j) for j in targ_fields)
    print('\n    target fields:')
    for j in targ_fields: print('        -  ' + j)


    # check if the pipelined datafile has a corrected column
    has_corr = has_corrected_column(msfile)
    use_col = 'corrected' if has_corr else 'data'


    # processed directory
    if not os.path.exists(proc_dir + EB[i]):
        os.system('mkdir ' + proc_dir + EB[i])



    ### loop over each field
    for j in range(len(targ_fields)):

        print('\n    spectral averaging data for ' + targs[j] + ' .... ')


        # identify which SPWs have useful data for this target
        msmd = casatools.msmetadata()
        msmd.open(msfile)
        SPWID = msmd.spwsforfield(targ_fields[j])
        spws = ','.join(map(str, SPWID))
        msmd.close()

        
        # spectral averaging 
        out_ms = proc_dir + EB[i] + targs[j] + '.' + band + '.reduced.ms'
        os.system('rm -rf ' + out_ms + '*')
        mstransform(vis=msfile, outputvis=out_ms, datacolumn=use_col, spw=spws, 
                    field=targ_fields[j], chanaverage=True, chanbin=chbin)


    print('----------------------------\n')
