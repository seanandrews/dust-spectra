targ = {}

targ['FMTau'] = {
    'name': 'FMTau', 'label': 'FM Tau',
    'vlabel': 'FM_Tau', 'alabel': 'FMTau',
    'RA': '04:14:13.58', 'DEC': '28:12:49.17', 
    'mua':   8.383, 'mud': -24.540,
    'B4h': {'B4h_01': {'selfcal': True, 
                       'psolint': ['inf', '6.1s'], 
                       'asolint': ['inf', '6.1s']}},
    'B4l': {'B4l_01': {'selfcal': True, 
                       'psolint': ['inf', '10.1s'],
                       'asolint': ['inf']}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': True, 
                       'psolint': ['inf', '20.2s'],
                       'asolint': ['inf', '20.2s'], 
                       'imscl': 2}},
    'B1':  {'B1_01_1': {'selfcal': True, 
                        'psolint': ['inf', 'int'],
                        'asolint': ['inf', 'int']},
            'B1_01_2': {'selfcal': True, 
                        'psolint': ['inf', 'int'],
                        'asolint': ['inf', 'int']}},
    'U':   {'U01_1': {'selfcal': True, 
                      'psolint': ['inf', '75s'], 
                      'asolint': ['inf'], 
                      'sc_nt': 10., 'nt': 10., 'nterms': 3},
            'U01_2': {'selfcal': True, 'sc_mode': 'PER-SPW',
                      'psolint': ['inf', '75s', '15s'], 
                      'asolint': ['inf', '75s'], 
                      'sc_nt': 100., 'sc_lnt': 20, 'nt': 100., 'lnt': 20.},
            'U11_1': {'selfcal': True, 'sc_mode': 'PER-SPW',
                      'psolint': ['inf', '75s', '15s'], 
                      'asolint': ['inf', '75s'], 
                      'sc_nt': 100., 'sc_lnt': 20, 'nt': 10.0},
            'offs': [0.16, -0.63]},
    'X':   {'X01_1': {'selfcal': True, 'sc_mode': 'PER-SPW',
                      'psolint': ['inf', '63s', '21s'], 
                      'asolint': ['inf', '63s'], 
                      'sc_nt': 50.0},
            'X15_1': {'selfcal': True, 'sc_mode': 'PER-SPW',
                      'psolint': ['inf', '63s'],
                      'asolint': ['inf'], 
                      'sc_nt': 50.0},
            'offs': [0.08, -0.50]}
}


targ['FNTau'] = {
    'name': 'FNTau', 'label': 'FN Tau',
    'vlabel': 'FN_Tau', 'alabel': 'FNTau',
    'RA': '04:14:14.59', 'DEC': '28:27:58.07', 
    'mua':   9.344, 'mud': -23.839,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf'], 
                       'asolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': False},
          'U01_2': {'selfcal': False},
          'offs': [0.17, -0.61]},
    'X': {'X01_1': {'selfcal': True,
                    'psolint': ['inf'], 'asolint': ['inf']},
          'offs': [-0.58, 0.51]}
}


targ['CWTau'] = {
    'name': 'CWTau', 'label': 'CW Tau',
    'vlabel': 'CW_Tau', 'alabel': 'CWTau',
    'RA': '04:14:17.00', 'DEC': '28:10:57.77', 
    'mua':   8.144, 'mud': -24.206,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nterms': 3},
          'U01_2': {'selfcal': True,
                    'psolint': ['inf', '75s'], 
                    'asolint': ['inf'],
                    'nt': 10.0, 'nterms': 3},
          'U11_1': {'selfcal': True,
                    'psolint': ['inf', '75s'], 
                    'asolint': ['inf'],
                    'nt': 20.0, 'nterms': 3},
          'offs': [0.15, -0.61]},
    'X': {'X01_1': {'selfcal': True, 'sc_mode': 'PER-SPW',
                    'psolint': ['inf', '63s', '21s'], 
                    'asolint': ['inf', '63s'],
                    'nt': 9, 'sc_nt': 50},
          'offs': [0.15, -0.61]}
}


targ['CIDA1'] = {
    'name': 'CIDA1', 'label': 'CIDA 1',
    'vlabel': 'CIDA_1', 'alabel': 'CIDA1',
    'RA': '04:14:17.61', 'DEC': '28:06:09.65', 
    'mua':   8.285, 'mud': -23.607,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}}, 
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}} 
}


targ['MHO1'] = {
    'name': ['MHO1', 'MHO2'], 
    'label': ['MHO 1', 'MHO 2'],
    'vlabel': 'MHO_2', 'alabel': 'MHO1-2',
    'RA': ['04:14:26.27', '04:14:26.40'],
    'DEC': ['28:06:03.27', '28:05:59.64'],
    'mua': [  7.954,   9.889], 'mud': [-26.469, -25.386],
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_07_1': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'U': {'U01_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'nt': 10.0},
          'U01_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': []},
          'offs': [[-1.53, 2.96], [0.24, -0.64]]},
    'X': {'X01_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [[-1.53, 2.96], [0.24, -0.64]]} 
}


targ['FPTau'] = {
    'name': 'FPTau', 'label': 'FP Tau',
    'vlabel': 'FP_Tau', 'alabel': 'FPTau',
    'RA': '04:14:47.30', 'DEC': '26:46:26.41', 
    'mua':   8.990, 'mud': -22.658,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': False},
          'U01_2': {'selfcal': False},
          'U11_1': {'selfcal': False},
          'offs': [0.19, -0.58]},
    'X': {'X01_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X15_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [0.19, -0.58]} 
}


targ['CXTau'] = {
    'name': 'CXTau', 'label': 'CX Tau',
    'vlabel': 'CX_Tau', 'alabel': 'CXTau',
    'RA': '04:14:47.86', 'DEC': '26:48:11.01',
    'mua':   8.745, 'mud': -22.530,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': False},
          'U01_2': {'selfcal': False},
          'U11_1': {'selfcal': False},
          'offs': [0.20, -0.58]},
    'X': {'X01_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'nt': 10., 'imscl': 2},
          'X15_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'nt': 10., 'imscl': 2},
          'offs': [0.50, -0.70]}
}


targ['J04153916']  = {
    'name': 'J04153916', 'label': 'J04153916+2818586',
    'vlabel': 'J04153916', 'alabel': 'J04153916',
    'RA': '04:15:39.16', 'DEC': '28:18:58.53',
    'mua':   9.547, 'mud': -24.137,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': False},
          'U01_2': {'selfcal': False},
          'offs': [0.20, -0.61]},
    'X': {'X01_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 10.},
          'offs': [0.20, -0.61]}
}


targ['IRAS04125'] = {
    'name': 'IRAS04125', 'label': 'IRAS 04125+2902',
    'vlabel': 'IRAS_04125', 'alabel': 'IRAS04125',
    'RA': '04:15:42.79', 'DEC': '29:09:59.83',
    'mua':  12.104, 'mud': -18.145,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}}, 
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_07_1': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': False},
          'U01_2': {'selfcal': False},
          'U11_1': {'selfcal': False}},
    'X': {'X01_1': {'selfcal': False},
          'X15_1': {'selfcal': False},
          'offs': [0.35, -0.46]}
}


targ['J04155799'] = {
    'name': 'J04155799', 'label': 'J04155799+2746175',
    'vlabel': 'J04155799', 'alabel': 'J04155799',
    'RA': '04:15:58.00', 'DEC': '27:46:17.33',
    'mua':   8.940, 'mud': -24.438,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': False},
          'U01_2': {'selfcal': False},
          'offs': [0.24, -0.63]},
    'X': {'X02_1': {'selfcal': False},
          'X02_2': {'selfcal': False},
          'offs': [0.24, -0.63]}
}


targ['CYTau'] = {
    'name': 'CYTau', 'label': 'CY Tau',
    'vlabel': 'CY_Tau', 'alabel': 'CYTau',
    'RA': '04:17:33.73', 'DEC': '28:20:46.81',
    'mua':   8.886, 'mud': -25.679,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'U': {'U01_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nt': 4.0, 'lnt': 1.5}, 
          'U01_2': {'selfcal': True,
                    'psolint': ['inf'],
                    'nt': 4.0, 'lnt': 1.5},
          'offs': [0.25, -0.66]},
    'X': {'X02_1': {'selfcal': True,
                    'psolint': ['inf', '63s'], 
                    'asolint': ['inf'],
                    'sc_nt': 10., 'nt': 10., 'imscl': 2},
          'X02_2': {'selfcal': True,
                    'psolint': ['inf', '63s'], 
                    'asolint': ['inf'],
                    'sc_nt': 10., 'nt': 10., 'imscl': 2},
          'offs': [0.25, -0.66]}
}


targ['KPNO10'] = {
    'name': 'KPNO10', 'label': 'KPNO 10',
    'vlabel': 'KPNO_10', 'alabel': 'KPNO10',
    'RA': '04:17:49.56', 'DEC': '28:13:31.77',
    'mua':   8.800, 'mud': -25.182,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_02_1': {'selfcal': False},
           'B1_02_2': {'selfcal': False},
           'B1_02_3': {'selfcal': False},
           'B1_02_4': {'selfcal': False}},
    'U': {'U02_1': {'selfcal': False},
          'U02_2': {'selfcal': False},
          'U11_1': {'selfcal': False},
          'offs': [0.26, -0.64]},
    'X': {'X02_1': {'selfcal': False},
          'X02_2': {'selfcal': False},
          'offs': [0.26, -0.64]}
}


targ['V409Tau'] = {
    'name': 'V409Tau', 'label': 'V409 Tau',
    'vlabel': 'V409_Tau', 'alabel': 'V409Tau',
    'RA': '04:18:10.78', 'DEC': '25:19:57.38',
    'mua':   8.798, 'mud': -23.448,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U02_1': {'selfcal': False},
          'U02_2': {'selfcal': False},
          'U11_1': {'selfcal': False},
          'offs': [0.18, -0.60]},
    'X': {'X03_1': {'selfcal': False, 
                    'nt': 4}, 
          'X03_2': {'selfcal': False,
                    'nt': 4},
          'X15_1': {'selfcal': False,
                    'nt': 4},
          'offs': [0.18, -0.60]}
}


targ['V410Xray2'] = {
    'name': 'V410Xray2', 'label': 'V410 X-ray 2',
    'vlabel': 'V410_X-ray_2', 'alabel': 'V410Xray2',
    'RA': '04:18:34.45', 'DEC': '28:30:30.23',
    'mua':  10., 'mud': -20.,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U02_1': {'selfcal': False},
          'U02_2': {'selfcal': True,
                    'psolint': ['inf'],
                    'offs': [0.29, -0.51]}},
    'X': {'X02_1': {'selfcal': True,
                    'psolint': ['inf'],
                    'sc_nt': 10., 'imscl': 3, 'nterms': 3},
          'X02_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 10., 'imscl': 3, 'nterms': 3},
          'offs': [0.29, -0.75]}
}


targ['V892Tau'] = {
    'name': 'V892Tau', 'label': 'V892 Tau',
    'vlabel': 'V892_Tau', 'alabel': 'V892Tau',
    'RA': '04:18:40.62', 'DEC': '28:19:15.63',
    'mua':   3.517, 'mud': -28.806,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_07_1': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'U': {'U02_1': {'selfcal': True,
                    'psolint': ['inf']},
          'U02_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf']},
          'offs': [0.14, -0.73]},
    'X': {'X03_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X03_2': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [0.14, -0.73]}
}


targ['LR1'] = {
    'name': 'LR1', 'label': 'LR 1',
    'vlabel': 'LR_1', 'alabel': 'LR1',
    'RA': '04:18:41.33', 'DEC': '28:27:25.01',
    'mua':  10., 'mud': -20.,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U02_1': {'selfcal': False},
          'U02_2': {'selfcal': False},
          'U11_1': {'selfcal': False},
          'offs': [0.23, -0.51]},
    'X': {'X03_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X03_2': {'selfcal': True, 
                    'psolint': ['inf']},
          'X15_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [0.23, -0.51]} 
}


targ['BPTau'] = {
    'name': 'BPTau', 'label': 'BP Tau',
    'vlabel': 'BP_Tau', 'alabel': 'BPTau',
    'RA': '04:19:15.83', 'DEC': '29:06:26.93',
    'mua':   8.889, 'mud': -26.011,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': False},
          'U03_2': {'selfcal': False},
          'offs': [0.17, -0.66]},
    'X': {'X04_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [0.17, -0.66]}
}


targ['J04202144'] = {
    'name': 'J04202144', 'label': 'J04202144+2813491',
    'vlabel': 'J04202144', 'alabel': 'J04202144',
    'RA': '04:20:21.44', 'DEC': '28:13:49.17',
    'mua':  10., 'mud': -26.,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': True,
                    'psolint': ['inf']},
          'U03_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'nterms': 3},
          'U12_1': {'selfcal': True,
                    'psolint': ['inf'],
                    'nterms': 3}},
    'X': {'X04_1': {'selfcal': True, 
                    'psolint': ['inf'],
                    'nt': 4},
          'X16_1': {'selfcal': True, 
                    'psolint': ['inf']}, 
          'X16_2': {'selfcal': True, 
                    'psolint': ['inf'],
                    'nt': 4},
          'offs': [0.22, -0.67]} 
}


targ['J04202555'] = {
    'name': 'J04202555', 'label': 'J04202555+2700355',
    'vlabel': 'J04202555', 'alabel': 'J04202555',
    'RA': '04:20:25.56', 'DEC': '27:00:35.55',
    'mua':  11.175, 'mud': -17.696,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_02_1': {'selfcal': False},
           'B1_02_2': {'selfcal': False},
           'B1_02_3': {'selfcal': False},
           'B1_02_4': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': False},
          'U03_2': {'selfcal': False},
          'U12_1': {'selfcal': False}},
    'X': {'X03_1': {'selfcal': False},
          'X03_2': {'selfcal': False},
          'offs': [0.33, -0.45]}
}


targ['DETau'] = {
    'name': 'DETau', 'label': 'DE Tau',
    'vlabel': 'DE_Tau', 'alabel': 'DETau',
    'RA': '04:21:55.63', 'DEC': '27:55:06.18',
    'mua':  10.624, 'mud': -27.198,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': False},
          'U03_2': {'selfcal': False},
          'U12_1': {'selfcal': False}},
    'X': {'X04_1': {'selfcal': False, 
                    'imscl': 3},
          'X16_1': {'selfcal': False, 
                    'imscl': 3},
          'X16_2': {'selfcal': False, 
                    'imscl': 3},
          'offs': [0.20, -0.70]}
}


targ['RYTau'] = {
    'name': 'RYTau', 'label': 'RY Tau',
    'vlabel': 'RY_Tau', 'alabel': 'RYTau',
    'RA': '04:21:57.41', 'DEC': '28:26:35.56',
    'mua':   8.744, 'mud': -27.002
}


targ['IRAS04196'] = {
    'name': 'IRAS04196', 'label': 'IRAS 04196+2638',
    'vlabel': 'IRAS_04196', 'alabel': 'IRAS04196',
    'RA': '04:22:47.88', 'DEC': '26:45:52.87',
    'mua':  11.595, 'mud': -17.399,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U02_1': {'selfcal': False},
          'U02_2': {'selfcal': False},
          'U11_1': {'selfcal': False}},
    'X': {'X03_1': {'selfcal': False},
          'X03_2': {'selfcal': False},
          'X15_1': {'selfcal': False},
          'offs': [0.30, -0.45]}
}


targ['IRAS04200'] = {
    'name': 'IRAS04200', 'label': 'IRAS 04200+2759',
    'vlabel': 'IRAS_04200', 'alabel': 'IRAS04200',
    'RA': '04:23:07.78', 'DEC': '28:05:57.47',
    'mua':   9.825, 'mud': -26.710,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': False},
          'U03_2': {'selfcal': False},
          'U12_1': {'selfcal': False}},
    'X': {'X04_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nterms': 3},
          'X16_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nterms': 3},
          'X16_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nterms': 3},
          'offs': [0.30, -0.68]}
}


targ['FTTau'] = {
    'name': 'FTTau', 'label': 'FT Tau',
    'vlabel': 'FT_Tau', 'alabel': 'FTTau',
    'RA': '04:23:39.19', 'DEC': '24:56:14.25',
    'mua':   7.448, 'mud': -21.849
}


targ['IPTau'] = {
    'name': 'IPTau', 'label': 'IP Tau',
    'vlabel': 'IP_Tau', 'alabel': 'IPTau',
    'RA': '04:24:57.08', 'DEC': '27:11:56.54',
    'mua':   8.308, 'mud': -26.541,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'nt': 10.0, 'nterms': 3},
          'U03_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'nterms': 3},
          'U12_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'nt': 10.0, 'nterms': 3}},
    'X': {'X04_1': {'selfcal': True,
                    'psolint': ['inf', '63s'], 
                    'asolint': ['inf']},
          'X15_1': {'selfcal': True,
                    'psolint': ['inf', '63s'],
                    'asolint': ['inf']},
          'offs': [0.19, -0.68]}
}


targ['DGTau'] = {
    'name': 'DGTau', 'label': 'DG Tau',
    'vlabel': 'DG_Tau', 'alabel': 'DGTau',
    'RA': '04:27:04.69', 'DEC': '26:06:16.06',
    'mua':   5.514, 'mud': -20.478,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': True,
                       'psolint': ['inf', 'int'],
                       'asolint': ['inf']}},
    'U': {'U02_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf']},
          'U02_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'nt': 10.0}},
    'X': {'X03_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X03_2': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [0.11, -0.52]}
}


targ['IRAS04260'] = {
    'name': 'IRAS04260', 'label': 'IRAS 04260+2642',
    'vlabel': 'IRAS_04260', 'alabel': 'IRAS04260',
    'RA': '04:29:04.98', 'DEC': '26:49:07.19',
    'mua':   6.909, 'mud': -18.699,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': False},
          'U03_2': {'selfcal': False},
          'U11_1': {'selfcal': False}},
    'X': {'X04_1': {'selfcal': False},
          'X15_1': {'selfcal': False},
          'offs': [0.30, -0.47]}
}


targ['XEST13-010'] = {
    'name': 'XEST13-010', 'label': 'XEST 13-010',
    'vlabel': 'XEST_13-010', 'alabel': 'XEST13-010',
    'RA': '04:29:36.06', 'DEC': '24:35:55.59',
    'mua':   8.637, 'mud': -20.641,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U02_1': {'selfcal': True,
                    'psolint': ['inf']},
          'U02_2': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X03_1': {'selfcal': False}, 
          'X03_2': {'selfcal': False},
          'offs': [0.15, -0.85]}
}


targ['IQTau'] = {
    'name': 'IQTau', 'label': 'IQ Tau',
    'vlabel': 'IQ_Tau', 'alabel': 'IQTau',
    'RA': '04:29:51.56', 'DEC': '26:06:44.86',
    'mua':   5.951, 'mud': -21.309,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': True,
                    'psolint': ['inf']},
          'U03_2': {'selfcal': True,
                    'psolint': ['inf']},
          'U12_1': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X04_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X16_1': {'selfcal': True, 
                    'psolint': ['inf']}, 
          'X16_2': {'selfcal': True, 
                    'psolint': ['inf']},
          'off': [0.19, -0.54]}
}


targ['UXTau'] = {
    'name': ['UXTauA', 'UXTauB', 'UXTauC'],
    'label': ['UX Tau A', 'UX Tau B', 'UX Tau C'],
    'vlabel': 'UX_Tau_A', 'alabel': 'UXTau',
    'RA': ['04:30:04.00', '04:30:03.58', '04:30:03.99'],
    'DEC': ['18:13:49.47', '18:13:49.48', '18:13:46.79'],
    'mua': [ 12.850,  13.732,  12.560],
    'mud': [-17.335, -20.007, -19.804],
    'B4h': {'B4h_02': {'selfcal': False}},
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}},
    'B1': {'B1_06_1': {'selfcal': False}},
    'K': {'K06_1': {'selfcal': False}},
    'U': {'U04_1': {'selfcal': False},
          'U04_2': {'selfcal': False}},
    'X': {'X05_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10., 'imscl': 3, 'nterms': 3},
          'X17_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10., 'imscl': 3, 'nterms': 3},
          'offs': [[0.38, -0.41], [-5.58, -0.47], [0.23, -3.15]]}
}


targ['ZZTauIRS'] = {
    'name': 'ZZTauIRS', 'label': 'ZZ Tau IRS',
    'vlabel': 'ZZ_Tau_IRS', 'alabel': 'ZZTauIRS',
    'RA': '04:30:51.72', 'DEC': '24:41:47.46',
    'mua':  10.675, 'mud': -14.991,
    'B4h': {'B4h_04': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U02_1': {'selfcal': False},
          'U02_2': {'selfcal': False},
          'U12_1': {'selfcal': False}},
    'X': {'X06_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X16_1': {'selfcal': True, 
                    'psolint': ['inf']}, 
          'X16_2': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [0.26, -0.38]}
}


targ['HLTau'] = {
    'name': 'HLTau', 'label': 'HL Tau',
    'vlabel': 'HL_Tau', 'alabel': 'HLTau',
    'RA': '04:31:38.51', 'DEC': '18:13:57.86',
    'mua':   4.2, 'mud': -15.3
}


targ['Haro6-13'] = {
    'name': 'Haro6-13', 'label': 'Haro 6-13',
    'vlabel': 'Haro_6-13', 'alabel': 'Haro6-13',
    'RA': '04:32:15.42', 'DEC': '24:28:59.58',
    'mua':   5.300, 'mud': -21.168,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': True,
                       'psolint': ['inf']}},
    'U': {'U02_1': {'selfcal': True,
                    'psolint': ['inf']},
          'U02_2': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X06_1': {'selfcal': True,
                    'psolint': ['inf'],
                    'nt': 4},
          'offs': [0.18, -0.54]}
}


targ['MHO6'] = {
    'name': 'MHO6', 'label': 'MHO 6',
    'vlabel': 'MHO_6', 'alabel': 'MHO6',
    'RA': '04:32:22.11', 'DEC': '18:27:42.65',
    'mua':  12.474, 'mud': -18.693,
    'B4h': {'B4h_02': {'selfcal': False}},
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}},
    'B1': {'B1_05_1': {'selfcal': False}},
    'U': {'U04_1': {'selfcal': False},
          'U04_2': {'selfcal': False},
          'U13_1': {'selfcal': False}},
    'X': {'X05_1': {'selfcal': False},
          'X17_1': {'selfcal': False},
          'offs': [0.32, -0.48]}
}


targ['GGTau'] = {
    'name': ['GGTauA', 'GGTauB'], 
    'label': ['GG Tau A', 'GG Tau B'],
    'vlabel': 'GG_Tau_A', 'alabel': 'GGTau',
    'RA': ['04:32:30.35', '04:32:30.28'], 
    'DEC': ['17:31:40.49', '17:31:30.45'],
    'mua': [ 13.209,  13.180], 'mud': [-18.211, -20.461],
    'B4h': {'B4h_02': {'selfcal': False}}, 
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}},
    'U': {'U04_1': {'selfcal': True,
                    'psolint': ['inf', '75s', '25s'], 
                    'asolint': ['inf']},
          'U04_2': {'selfcal': True,
                    'psolint': ['inf', '75s', '25s'], 
                    'asolint': ['inf']},
          'U13_1': {'selfcal': True,
                    'psolint': ['inf', '75s', '25s'], 
                    'asolint': ['inf']}},
    'X': {'X05_1': {'selfcal': True, 
                    'psolint': ['inf', '63s', '21s'], 
                    'asolint': ['inf', '63s'],
                    'sc_nt': 50., 'sc_lnt': 5, 'imscl': 4, 'nterms': 3},
          'X17_1': {'selfcal': True,
                    'psolint': ['inf', '63s', '21s'], 
                    'asolint': ['inf', '63s'],
                    'sc_nt': 50., 'sc_lnt': 5, 
                    'nt': 25, 'imscl': 4, 'nterms': 3},
          'offs': [[0.32, -0.47], [-0.68, -10.57]]}
}


targ['FY_FZTau'] = {
    'name': ['FYTau' 'FZTau'],
    'label': ['FY Tau', 'FZ Tau'],
    'vlabel': 'FY_Tau', 'alabel': 'FY-FZTau',
    'RA': ['04:32:30.58', '04:32:31.76'],
    'DEC': ['24:19:57.36', '24:20:03.06'],
    'mua': [  6.842,   7.308], 'mud': [-21.546, -21.396],
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']},
           'B1_01_2': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'U': {'U05_1': {'selfcal': True, 'sc_mode': 'PER-SPW',
                    'psolint': ['inf', '75s'], 
                    'nt': 20.0},
          'U13_1': {'selfcal': True, 'sc_mode': 'PER-SPW',
                    'psolint': ['inf', '75s'],
                    'nt': 20.0}},
    'X': {'X06_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10.},
          'offs': [[-7.90, -3.70], [8.24, 2.30]]}
}


targ['UZTau'] = {
    'name': ['UZTauE', 'UZTauW'],
    'label': ['UZ Tau E', 'UZ Tau W'],
    'vlabel': 'UZ_Tau_E', 'alabel': 'UZTau',
    'RA': ['04:32:43.07', '04:32:42.81'],
    'DEC': ['25:52:31.01', '25:52:31.20'],
    'mua': [  5.460,   1.662], 'mud': [-22.021, -18.815],
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': True,
                    'psolint': ['inf']},
          'U03_2': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X04_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X16_1': {'selfcal': True, 
                    'psolint': ['inf']}, 
          'X16_2': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [[0.11, -0.57], [-3.49, -0.29]]} 
}


targ['V807Tau'] = {
    'name': 'V807Tau', 
    'label': 'V807 Tau',
    'vlabel': 'V807_Tau', 'alabel': 'V807Tau',
    'RA': '04:33:06.64', 'DEC': '24:09:54.98',
    'mua':   5.800, 'mud': -16.252,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_02_1': {'selfcal': False,
                       'psolint': ['inf'],
                       'asolint': ['inf']},
           'B1_02_2': {'selfcal': False},
           'B1_02_3': {'selfcal': False},
           'B1_02_4': {'selfcal': False}},
    'U': {'U05_1': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X07_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 20.}, 
          'X07_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 20.},
          'offs': [0.20, -0.41]}
}


targ['IRAS04301'] = {
    'name': 'IRAS04301', 'label': 'IRAS 04301+2608',
    'vlabel': 'IRAS_04301', 'alabel': 'IRAS04301',
    'RA': '04:33:14.36', 'DEC': '26:14:23.46',
    'mua':   7.746, 'mud': -17.166,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_02_1': {'selfcal': False},
           'B1_02_2': {'selfcal': False},
           'B1_02_3': {'selfcal': False},
           'B1_02_4': {'selfcal': False}},
    'U': {'U07_1': {'selfcal': False}},
    'X': {'X10_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10., 'imscl': 2, 'nterms': 3},
          'offs': [0.17, -0.44]}
}


targ['J04333278'] = {
    'name': 'J04333278', 'label': 'J04333278+1800436',
    'vlabel': 'J04333278', 'alabel': 'J04333278',
    'RA': '04:33:32.81', 'DEC': '18:00:43.61',
    'mua':  13.704, 'mud': -18.178,
    'B4h': {'B4h_02': {'selfcal': False}},
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}},
    'B1': {'B1_09_1': {'selfcal': False,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'U': {'U04_1': {'selfcal': True,
                    'psolint': ['inf', '75s', '15s'], 
                    'asolint': ['inf', '75s']},
          'U04_2': {'selfcal': True,
                    'psolint': ['inf', '75s', '15s'], 
                    'asolint': ['inf', '75s'],
                    'nt': 10.0},
          'U13_1': {'selfcal': True,
                    'psolint': ['inf', '75s', '15s'], 
                    'asolint': ['inf', '75s'],
                    'nt': 10.0}},
    'X': {'X05_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10.}, 
          'X17_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10.}, 
          'offs': [0.30, 0.05]}
}


targ['GI_GKTau'] = {
    'name': ['GITau', 'GKTau'],
    'label': ['GI Tau', 'GK Tau'],
    'vlabel': 'GK_Tau', 'alabel': 'GI-GKTau',
    'RA': ['04:33:34.06', '04:33:34.56'],
    'DEC': ['24:21:17.07', '24:21:05.86'],
    'mua': [  5.764,   7.465], 'mud': [-20.642, -20.510],
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U06_1': {'selfcal': False},
          'U06_2': {'selfcal': False}},
    'X': {'X08_1': {'selfcal': False},
          'X09_1': {'selfcal': False},
          'offs': [[-3.30, 5.08], [3.58, -6.13]]}
}


targ['J04333905'] = {
    'name': 'J04333905', 'label': 'J04333905+2227207',
    'vlabel': 'J04333905', 'alabel': 'J04333905',
    'RA': '04:33:39.08', 'DEC': '22:27:20.44',
    'mua':   6., 'mud': -20.,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U05_1': {'selfcal': False},
          'U12_1': {'selfcal': False}},
    'X': {'X07_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 8.0, 'imscl': 2, 'nterms': 3},
          'X07_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 8.0, 'imscl': 2, 'nterms': 3},
          'X16_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 8.0, 'imscl': 2, 'nterms': 3},
          'X16_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 8.0, 'imscl': 2, 'nterms': 3},
          'offs': [0.19, -0.51]}
}


targ['DLTau'] = {
    'name': 'DLTau', 'label': 'DL Tau',
    'vlabel': 'DL_Tau', 'alabel': 'DLTau',
    'RA': '04:33:39.08', 'DEC': '25:20:38.10',
    'mua':   9.252, 'mud': -18.497
}


targ['J04334171'] = {
    'name': 'J04334171', 'label': 'J04334171+1750402',
    'vlabel': 'J04334171', 'alabel': 'J04334171',
    'RA': '04:33:41.73', 'DEC': '17:50:40.14',
    'mua':  12.587, 'mud': -19.651,
    'B4h': {'B4h_02': {'selfcal': False}}, 
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}}, 
    'B1': {'B1_10_1': {'selfcal': True,
                       'psolint': ['inf', 'int'],
                       'asolint': ['inf', 'int']}},
    'U': {'U04_1': {'selfcal': True,
                    'psolint': ['inf', '75s', '15s'], 
                    'asolint': ['inf', '75s'],
                    'nterms': 3},
          'U04_2': {'selfcal': True,
                    'psolint': ['inf', '75s', '15s'], 
                    'asolint': ['inf', '75s'],
                    'nt': 10.0, 'nterms': 3}},
    'X': {'X05_1': {'selfcal': True, 'sc_mode': 'PER-SPW',
                    'psolint': ['inf', '63s', '21s'], 
                    'asolint': ['inf', '63s'],
                    'sc_nt': 40., 'nt': 15.},
          'X06_1': {'selfcal': True,
                    'psolint': ['inf', '63s', '21s'], 
                    'asolint': ['inf', '63s'],
                    'sc_nt': 25., 'nt': 10., 'nterms': 3},
          'offs': [0.36, -0.50]}
}


targ['J04334465'] = {
    'name': 'J04334465', 'label': 'J04334465+2615005',
    'vlabel': 'J04334465', 'alabel': 'J04334465',
    'RA': '04:33:44.66', 'DEC': '26:15:00.44',
    'mua':   8.054, 'mud': -17.747,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U03_1': {'selfcal': False},
          'U03_2': {'selfcal': False},
          'U12_1': {'selfcal': False}},
    'X': {'X09_1': {'selfcal': False},
          'X16_1': {'selfcal': False},
          'X16_2': {'selfcal': False, 
                    'nt': 4},
          'offs': [0.22, -0.45]}
}


targ['DMTau'] = {
    'name': 'DMTau', 'label': 'DM Tau',
    'vlabel': 'DM_Tau', 'alabel': 'DMTau',
    'RA': '04:33:48.73', 'DEC': '18:10:09.97',
    'mua':  11.691, 'mud': -18.292,
    'B4h': {'B4h_02': {'selfcal': False}},
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}}, 
    'U': {'U04_1': {'selfcal': False},
          'U04_2': {'selfcal': False},
          'U13_1': {'selfcal': False}},
    'X': {'X06_1': {'selfcal': False, 
                    'nt': 4.}, 
          'X17_1': {'selfcal': False,
                    'nt': 4.}, 
          'offs': [0.24, -0.47]}
}


targ['CITau'] = {
    'name': 'CITau', 'label': 'CI Tau',
    'vlabel': 'CI_Tau', 'alabel': 'CITau',
    'RA': '04:33:52.01', 'DEC': '22:50:32.09',
    'mua':   8.942, 'mud': -17.079
}


targ['AATau'] = {
    'name': 'AATau', 'label': 'AA Tau',
    'vlabel': 'AA_Tau', 'alabel': 'AATau',
    'RA': '04:34:55.42', 'DEC': '24:28:53.03',
    'mua':   5.323, 'mud': -20.680,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'U': {'U05_1': {'selfcal': False},
          'U12_1': {'selfcal': False}},
    'X': {'X09_1': {'selfcal': False, 
                    'nt': 4.},
          'X16_1': {'selfcal': False, 
                    'nt': 4.}, 
          'X16_2': {'selfcal': False, 
                    'nt': 4.},
          'offs': [0.14, -0.53]}
}


targ['HOTau'] = {
    'name': 'HOTau', 'label': 'HO Tau',
    'vlabel': 'HO_Tau', 'alabel': 'HOTau',
    'RA': '04:35:20.21', 'DEC': '22:32:14.56',
    'mua':   9.721, 'mud': -16.898,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U05_1': {'selfcal': False},
          'U13_1': {'selfcal': False}},
    'X': {'X07_1': {'selfcal': False},
          'X07_2': {'selfcal': False},
          'X16_1': {'selfcal': False},
          'X16_2': {'selfcal': False},
          'offs': [0.25, -0.43]}
}


targ['DNTau'] = {
    'name': 'DNTau', 'label': 'DN Tau',
    'vlabel': 'DN_Tau', 'alabel': 'DNTau',
    'RA': '04:35:27.38', 'DEC': '24:14:58.91',
    'mua':   6.056, 'mud': -20.864,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'U': {'U06_1': {'selfcal': False},
          'U06_2': {'selfcal': False}},
    'X': {'X09_1': {'selfcal': True, 
                    'psolint': ['inf'],
                    'nt': 4},
          'offs': [0.18, -0.53]}
}


targ['HQTau'] = {
    'name': 'HQTau', 'label': 'HQ Tau',
    'vlabel': 'HQ_Tau', 'alabel': 'HQTau',
    'RA': '04:35:47.34', 'DEC': '22:50:21.69',
    'mua':  10.868, 'mud': -18.980,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}}
}


targ['HPTau'] = {
    'name': 'HPTau', 'label': 'HP Tau',
    'vlabel': 'HP_Tau', 'alabel': 'HPTau',
    'RA': '04:35:52.78', 'DEC': '22:54:23.16',
    'mua':   9.037, 'mud': -13.853,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U06_1': {'selfcal': True,
                    'psolint': ['inf']},
          'U06_2': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X09_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X17_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'nt': 7.}, 
          'offs': [0.35, -0.35]}
}


targ['DOTau'] = {
    'name': 'DOTau', 'label': 'DO Tau',
    'vlabel': 'DO_Tau', 'alabel': 'DOTau',
    'RA': '04:38:28.58', 'DEC': '26:10:49.47',
    'mua':   6.268, 'mud': -21.047,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'U': {'U07_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'imscl': 2}},
    'X': {'X10_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10., 'nterms': 3},
          'offs': [0.60, -0.53]}
}


targ['HVTau'] = {
    'name': ['HVTauAB', 'HVTauC'], 
    'label': ['HV Tau AB', 'HV Tau/c'],
    'vlabel': 'HV_Tau_C', 'alabel': 'HVTau',
    'RA': ['04:38:35.29', '04:38:35.51'], 
    'DEC': ['26:10:38.64', '26:10:41.32'],
    'mua': [  4.776,   4.776], 'mud': [-21.377, -21.377],
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_07_1': {'selfcal': False}},
    'U': {'U07_1': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X10_1': {'selfcal': True,
                    'psolint': ['inf', '63s'], 
                    'asolint': ['inf'],
                    'sc_nt': 50., 'sc_lnt': 5, 'nt': 4},
          'offs': [[0.12, -0.55], [3.38, 2.33]]}
}


targ['J04385859'] = {
    'name': 'J04385859', 'label': 'J04385859+2336351',
    'vlabel': 'J04385859', 'alabel': 'J04385859',
    'RA': '04:38:58.60', 'DEC': '23:36:35.15',
    'mua':   8.091, 'mud': -21.201,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3l': {'B3l_04': {'selfcal': False}}, 
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U07_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nt': 10.0, 'nterms': 3},
          'U13_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nt': 10.0, 'nterms': 3}},
    'X': {'X09_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'X17_1': {'selfcal': True, 
                    'psolint': ['inf']},
          'offs': [0.18, -0.54]} 
}


targ['LkCa15'] = {
    'name': 'LkCa15', 'label': 'LkCa 15',
    'vlabel': 'LkCa_15', 'alabel': 'LkCa15',
    'RA': '04:39:17.79', 'DEC': '22:21:03.39',
    'mua':  10.573, 'mud': -17.527
}


targ['ITG15'] = {
    'name': 'ITG15', 'label': 'ITG 15',
    'vlabel': 'ITG_15', 'alabel': 'ITG15',
    'RA': '04:39:44.88', 'DEC': '26:01:52.71',
    'mua':   6.687, 'mud': -21.949,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_02_1': {'selfcal': False},
           'B1_02_2': {'selfcal': False},
           'B1_02_3': {'selfcal': False},
           'B1_02_4': {'selfcal': False}}, 
    'U': {'U08_1': {'selfcal': False},
          'U09_1': {'selfcal': False}},
    'X': {'X11_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'nterms': 3},
          'X12_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'nterms': 3},
          'X12_2': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'nterms': 3},
          'offs': [0.16, -0.56]}
}


targ['IRAS04370'] = {
    'name': 'IRAS04370', 'label': 'IRAS 04370+2559',
    'vlabel': 'IRAS_04370', 'alabel': 'IRAS04370',
    'RA': '04:40:08.00', 'DEC': '26:05:25.43',
    'mua':   5.650, 'mud': -20.769,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_07_1': {'selfcal': False}},
    'U': {'U07_1': {'selfcal': False},
          'U13_1': {'selfcal': False}},
    'X': {'X12_1': {'selfcal': False, 
                    'imscl': 2},
          'X12_2': {'selfcal': False, 
                    'imscl': 2},
          'X17_1': {'selfcal': False,
                    'imscl': 2},
          'offs': [0.08, -0.53]}
}


targ['IRAS04385'] = {
    'name': 'IRAS04385', 'label': 'IRAS 04385+2550',
    'vlabel': 'IRAS_04385', 'alabel': 'IRAS04385',
    'RA': '04:41:38.83', 'DEC': '25:56:26.74',
    'mua':   6.167, 'mud': -19.329,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U07_1': {'selfcal': False},
          'U13_1': {'selfcal': False}},
    'X': {'X12_1': {'selfcal': False, 
                    'imscl': 3},
          'X12_2': {'selfcal': False, 
                    'imscl': 3},
          'X18_1': {'selfcal': False, 
                    'imscl': 3},
          'offs': [0.21, -0.49]}
}


targ['CIDA7'] = {
    'name': 'CIDA7', 'label': 'CIDA 7',
    'vlabel': 'CIDA_7', 'alabel': 'CIDA7',
    'RA': '04:42:21.02', 'DEC': '25:20:34.31',
    'mua':   4.633, 'mud': -19.774,
    'B4h': {'B4h_01': {'selfcal': False}}, 
    'B4l': {'B4l_01': {'selfcal': False}},
    'B3h': {'B3h_04': {'selfcal': True,
                       'psolint': ['inf']}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_01_1': {'selfcal': False},
           'B1_01_2': {'selfcal': False}},
    'U': {'U14_1': {'selfcal': False}},
    'X': {'X12_1': {'selfcal': False}, 
          'X12_2': {'selfcal': False},
          'X18_1': {'selfcal': False},
          'offs': [0.09, -0.50]}
}


targ['GOTau'] = {
    'name': 'GOTau', 'label': 'GO Tau',
    'vlabel': 'GO_Tau', 'alabel': 'GOTau',
    'RA': '04:43:03.08', 'DEC': '25:20:18.71',
    'mua':   4.736, 'mud': -20.109,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B3l': {'B3l_04': {'selfcal': False}},
    'B1': {'B1_11_1': {'selfcal': False}},
    'U': {'U07_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'imscl': 2, 'nterms': 3},
          'U14_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'imscl': 2, 'nterms': 3}},
    'X': {'X12_1': {'selfcal': True, 
                    'psolint': ['inf', '63s', '21s'], 
                    'asolint': ['inf', '63s'],
                    'sc_nt': 50.0, 'sc_lnt': 5.0, 
                    'nt': 5.0, 'imscl': 2, 'nterms': 3},
          'X12_2': {'selfcal': True, 
                    'psolint': ['inf', '63s', '21s'],
                    'asolint': ['inf', '63s'],
                    'sc_nt': 50.0, 'sc_lnt': 5.0,
                    'nt': 5.0, 'imscl': 2, 'nterms': 3},
          'X18_1': {'selfcal': True,
                    'psolint': ['inf', '63s', '21s'],
                    'asolint': ['inf', '63s'],
                    'sc_nt': 50.0, 'sc_lnt': 5.0,
                    'nt': 5.0, 'imscl': 2, 'nterms': 3},
          'offs': [0.18, -0.51]}
}


targ['IRAS04414'] = {
    'name': 'IRAS04414', 'label': 'IRAS 04414+2506',
    'vlabel': 'IRAS_04414', 'alabel': 'IRAS04414',
    'RA': '04:44:27.14', 'DEC': '25:12:16.43',
    'mua':   5.760, 'mud': -19.848,
    'B4h': {'B4h_01': {'selfcal': False}},
    'B4l': {'B4l_01': {'selfcal': False}}, 
    'B3h': {'B3h_04': {'selfcal': False}},
    'B1': {'B1_02_1': {'selfcal': False},
           'B1_02_2': {'selfcal': False},
           'B1_02_3': {'selfcal': False},
           'B1_02_4': {'selfcal': False}},
    'U': {'U09_1': {'selfcal': False},
          'U14_1': {'selfcal': False}},
    'X': {'X12_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'sc_nt': 15.0, 'sc_lnt': 5.0},
          'X13_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 15.0, 'sc_lnt': 5.0},
          'X12_2': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 15.0, 'sc_lnt': 5.0},
          'offs': [0.11, -0.51]}
}


targ['IRAS04429'] = {
    'name': 'IRAS04429', 'label': 'IRAS 04429+1550',
    'vlabel': 'IRAS_04429', 'alabel': 'IRAS04429',
    'RA': '04:45:51.35', 'DEC': '15:55:36.66',
    'mua':  11.614, 'mud': -18.058,
    'B4h': {'B4h_02': {'selfcal': False}},
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}},
    'B1': {'B1_05_1': {'selfcal': False}},
    'U': {'U10_1': {'selfcal': True,
                    'psolint': ['inf', '75s'], 
                    'asolint': ['inf']},
          'U14_1': {'selfcal': True,
                    'psolint': ['inf', '75s']}}, 
    'X': {'X13_1': {'selfcal': True, 
                    'psolint': ['inf', '63s', '21s']}, 
          'X18_1': {'selfcal': True,
                    'psolint': ['inf']},
          'offs': [0.28, -0.46]}
}


targ['DQTau'] = {
    'name': 'DQTau', 'label': 'DQ Tau',
    'vlabel': 'DQ_Tau', 'alabel': 'DQTau',
    'RA': '04:46:53.06', 'DEC': '17:00:00.14',
    'mua':   4.906, 'mud': -13.296,
    'B4h': {'B4h_02': {'selfcal': False}},
    'B4l': {'B4l_02': {'selfcal': False}},
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}},
    'U': {'U10_1': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X13_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'asolint': ['inf'],
                    'sc_nt': 10.0, 'nt': 7.0, 'imscl': 3},
          'offs': [0.15, -0.34]}
}


targ['Haro6-37'] = {
    'name': ['Haro6-37AB', 'Haro6-37C'],
    'label': ['Haro 6-37 AB', 'Haro 6-37 C'],
    'vlabel': 'Haro_6-37_C', 'alabel': 'Haro6-37',
    'RA': ['04:46:58.97', '04:46:59.09'],
    'DEC': ['17:02:37.89', '17:02:39.96'],
    'mua': [  4.952,   5.298], 'mud': [-13.086, -14.131],
    'B4h': {'B4h_02': {'selfcal': False}},
    'B4l': {'B4l_02': {'selfcal': False}}, 
    'B3h': {'B3h_02': {'selfcal': False}},
    'B3l': {'B3l_03': {'selfcal': False}},
    'B1': {'B1_06_1': {'selfcal': False}},
    'U': {'U10_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'imscl': 2},
          'U14_1': {'selfcal': False,
                    'imscl': 2}},
    'X': {'X13_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'sc_nt': 15.0, 'nt': 10.0, 'imscl': 5, 'nterms': 3},
          'X18_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 15.0, 'nt': 10.0, 'imscl': 5, 'nterms': 3},
          'offs': [[-0.02, -0.64], [1.71, 1.40]]}
}


targ['DRTau'] = {
    'name': 'DRTau', 'label': 'DR Tau',
    'vlabel': 'DR_Tau', 'alabel': 'DRTau',
    'RA': '04:47:06.22', 'DEC': '16:58:42.81',
    'mua':   5.207, 'mud': -13.889
}


targ['DSTau'] = {
    'name': 'DSTau', 'label': 'DS Tau',
    'vlabel': 'DS_Tau', 'alabel': 'DSTau',
    'RA': '04:47:48.60', 'DEC': '29:25:11.19',
    'mua':   5.049, 'mud': -24.439,
    'B4h': {'B4h_04': {'selfcal': False}}, 
    'B4l': {'B4l_04': {'selfcal': False}},
    'B3h': {'B3h_03': {'selfcal': False}},
    'B3l': {'B3l_01': {'selfcal': False}},
    'B1': {'B1_04_1': {'selfcal': False}},
    'U': {'U08_1': {'selfcal': False},
          'U15_1': {'selfcal': False}},
    'X': {'X14_1': {'selfcal': True,
                    'psolint': ['inf', '63s'],
                    'sc_nt': 25., 'nt': 10., 'imscl': 3, 'nterms': 3},
          'X14_2': {'selfcal': True,
                    'psolint': ['inf', '63s'],
                    'sc_nt': 25., 'nt': 10., 'imscl': 3, 'nterms': 3},
          'X18_1': {'selfcal': True,
                    'psolint': ['inf', '63s'],
                    'sc_nt': 25., 'nt': 10., 'imscl': 3, 'nterms': 3},
          'offs': [0.19, -0.63]}
}


targ['GMAur'] = {
    'name': 'GMAur', 'label': 'GM Aur',
    'vlabel': 'GM_Aur', 'alabel': 'GMAur',
    'RA': '04:55:10.98', 'DEC': '30:21:59.37',
    'mua':   3.748, 'mud': -24.298
}


targ['ABAur'] = {
    'name': 'ABAur', 'label': 'AB Aur',
    'vlabel': 'AB_Aur', 'alabel': 'ABAur',
    'RA': '04:55:45.85', 'DEC': '30:33:04.29',
    'mua':   4.018, 'mud': -24.027,
    'B4h': {'B4h_04': {'selfcal': True,
                       'psolint': ['inf', '20.16s']}},
    'B4l': {'B4l_04': {'selfcal': False}},
    'B3h': {'B3h_03': {'selfcal': False}},
    'B3l': {'B3l_01': {'selfcal': True,
                       'psolint': ['inf'],
                       'asolint': ['inf']}},
    'U': {'U08_1': {'selfcal': True,
                    'psolint': ['inf']}},
    'X': {'X14_1': {'selfcal': True, 'extend_peel': True,
                    'psolint': ['inf'], 
                    'sc_nt': 15., 'nt': 10., 'imscl': 3, 'nterms': 3},
          'X14_2': {'selfcal': True, 'extend_peel': True,
                    'psolint': ['inf'], 
                    'sc_nt': 15., 'nt': 10., 'imscl': 3, 'nterms': 3,
                    'pbmask': 0.2},
          'offs': [0.15, -0.61]}
}


targ['SUAur'] = {
    'name': 'SUAur', 'label': 'SU Aur',
    'vlabel': 'SU_Aur', 'alabel': 'SUAur',
    'RA': '04:55:59.39', 'DEC': '30:34:01.50',
    'mua':   4.185, 'mud': -24.304,
    'B4h': {'B4h_04': {'selfcal': False}},
    'B4l': {'B4l_04': {'selfcal': False}},
    'B3h': {'B3h_03': {'selfcal': False}},
    'B3l': {'B3l_01': {'selfcal': False}}, 
    'B1': {'B1_08_1': {'selfcal': False}},
    'U': {'U08_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'imscl': 2}},
    'X': {'X14_1': {'selfcal': True,
                    'psolint': ['inf', '63s', '21s'],
                    'asolint': ['inf'],
                    'sc_nt': 50., 'sc_lnt': 5, 
                    'nt': 15., 'imscl': 3, 'nterms': 3},
          'X14_2': {'selfcal': True,
                    'psolint': ['inf', '63s'],
                    'asolint': ['inf'],
                    'sc_nt': 50., 'sc_lnt': 5, 'imscl': 3, 'nterms': 3},
          'offs': [0.15, -0.62]}
}


targ['MWC480'] = {
    'name': 'MWC480', 'label': 'MWC 480',
    'vlabel': 'MWC_480', 'alabel': 'MWC480',
    'RA': '04:58:46.27', 'DEC': '29:50:36.99',
    'mua':   4.661, 'mud': -25.168
}


targ['V836Tau'] = {
    'name': 'V836Tau', 'label': 'V836 Tau',
    'vlabel': 'V836_Tau', 'alabel': 'V836Tau',
    'RA': '05:03:06.59', 'DEC': '25:23:19.61',
    'mua':   2.991, 'mud': -17.304,
    'B4h': {'B4h_04': {'selfcal': False}},
    'B4l': {'B4l_04': {'selfcal': False}}, 
    'B3h': {'B3h_03': {'selfcal': False}},
    'B3l': {'B3l_01': {'selfcal': False}},
    'B1': {'B1_08_1': {'selfcal': False}},
    'U': {'U10_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nt': 10.0, 'imscl': 5},
          'U15_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'nt': 10.0, 'imscl': 5, 'nterms': 2}},
    'X': {'X14_1': {'selfcal': True, 'sc_mode': 'PER-SPW', 'extend_peel': True,
                    'psolint': ['inf', '64s'],
                    'asolint': ['inf', '64s'],
                    'sc_nt': 40., 'nt': 40., 'imscl': 4, 'nterms': 3, 
                    'pbmask': 0.2},
          'X14_2': {'selfcal': True, 'sc_mode': 'PER-SPW', 'extend_peel': True,
                    'psolint': ['inf', '64s'],
                    'asolint': ['inf', '64s'],
                    'sc_nt': 40., 'nt': 25., 'imscl': 4, 'nterms': 3,
                    'pbmask': 0.2},
          'X18_1': {'selfcal': True, 'sc_mode': 'PER-SPW', 'extend_peel': True,
                    'psolint': ['inf', '64s'],
                    'asolint': ['inf', '64s'],
                    'sc_nt': 40., 'nt': 15., 'imscl': 4, 'nterms': 3,
                    'pbmask': 0.2},
          'offs': [-0.05, -0.44]}
}


targ['CIDA8'] = {
    'name': 'CIDA8', 'label': 'CIDA 8',
    'vlabel': 'CIDA_8', 'alabel': 'CIDA8',
    'RA': '05:04:41.40', 'DEC': '25:09:54.58',
    'mua':   2.379, 'mud': -16.979,
    'B4h': {'B4h_04': {'selfcal': False}},
    'B4l': {'B4l_04': {'selfcal': False}}, 
    'B3h': {'B3h_03': {'selfcal': False}},
    'B3l': {'B3l_01': {'selfcal': False}},
    'B1': {'B1_04_1': {'selfcal': False}},
    'U': {'U10_1': {'selfcal': False},
          'U15_1': {'selfcal': False}},
    'X': {'X14_1': {'selfcal': False},
          'X14_2': {'selfcal': False},
          'X18_1': {'selfcal': False},
          'offs': [0.10, -0.44]}
}


targ['MWC758'] = {
    'name': 'MWC758', 'label': 'MWC 758',
    'vlabel': 'MWC_758', 'alabel': 'MWC758',
    'RA': '05:30:27.53', 'DEC': '25:19:57.08', 
    'mua':   3.685, 'mud': -26.373,
    'B4h': {'B4h_03': {'selfcal': False}},
    'B4l': {'B4l_03': {'selfcal': False}},
    'B3h': {'B3h_01': {'selfcal': False}},
    'B3l': {'B3l_02': {'selfcal': False}},
    'B1': {'B1_03_1': {'selfcal': False}},
    'U': {'U10_1': {'selfcal': False},
          'U15_1': {'selfcal': False}},
    'X': {'X14_1': {'selfcal': False},
          'X14_2': {'selfcal': False},
          'X18_1': {'selfcal': False},
          'offs': [0.11, -0.67]}
}


targ['CQTau'] = {
    'name': 'CQTau', 'label': 'CQ Tau',
    'vlabel': 'CQ_Tau', 'alabel': 'CQTau',
    'RA': '05:35:58.47', 'DEC': '24:44:54.09', 
    'mua':   2.987, 'mud': -26.364,
    'B4h': {'B4h_03': {'selfcal': False}},
    'B4l': {'B4l_03': {'selfcal': False}},
    'B3h': {'B3h_01': {'selfcal': False}},
    'B3l': {'B3l_02': {'selfcal': False}},
    'B1': {'B1_03_': {'selfcal': False}},
    'U': {'U10_1': {'selfcal': True,
                    'psolint': ['inf'], 
                    'imscl': 2}},
    'X': {'X14_1': {'selfcal': True, 
                    'psolint': ['inf'], 
                    'sc_nt': 15., 'nt': 10., 'nterms': 3},
          'X14_2': {'selfcal': True,
                    'psolint': ['inf'], 
                    'sc_nt': 15., 'nt': 10., 'nterms': 3},
          'offs': [0.12, -0.67]}
}
