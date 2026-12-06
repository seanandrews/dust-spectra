import numpy as np

def VLA_flags(msfile):

    # parse the EB identifier based on msfile
    EB = msfile.split('/')[-2]

    rfi_flags = '0:0~8.010GHz,10:9.325~12GHz,11:9.457~9.481GHz,' + \
                '28:11.570~11.585GHz;11.606~11.626GHz,' + \
                '29:11.68~11.73GHz,31:11.96~15GHz'


    if EB == 'X03_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~7.990GHz,10:9.325~12GHz,11:9.457~9.481GHz,' + \
                     '28:11.63~11.65GHz,29:11.64~11.75GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/05/26/21:17:16~2025/05/26/21:17:18')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 antenna='ea05@E02,ea16@N01')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 field='XEST_13-010', uvrange='0~300m')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 field='XEST_13-010', spw='0,31')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='1',
                 timerange='2025/05/26/21:45:44~2025/05/26/21:46:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/05/26/20:25:00~2025/05/26/20:30:28,' + \
                           '2025/05/26/21:04:00~2025/05/26/21:12:16,' + \
                           '2025/05/26/21:14:45~2025/05/26/21:16:00,' + \
                           '2025/05/26/21:18:10~2025/05/26/22:24:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23',
                 timerange='2025/05/26/22:20:18~2025/05/26/22:20:24')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/05/26/20:42:04~2025/05/26/20:42:24')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/05/26/22:01:04~2025/05/26/22:01:18,' + \
                           '2025/05/26/21:58:24~2025/05/26/21:58:42')


    elif EB == 'X11_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~7.990GHz,10:9.325~12GHz,11:9.457~9.481GHz,' + \
                     '28:11.63~11.65GHz,29:11.64~11.75GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/05/31/20:06:07~2025/05/31/20:06:10,' + \
                           '2025/05/31/20:15:16~2025/05/31/20:15:35')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 uvrange='0~250m')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/05/31/20:08:30~2025/05/31/20:08:52,' + \
                           '2025/05/31/20:11:23~2025/05/31/20:13:15,' + \
                           '2025/05/31/20:42:42~2025/05/31/20:42:51,' + \
                           '2025/05/31/20:42:57~2025/05/31/20:43:00,' + \
                           '2025/05/31/21:51:00~2025/05/31/21:54:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='22~23,31',
                 timerange='2025/05/31/20:01:41~2025/05/31/20:01:45,' + \
                           '2025/05/31/20:02:15~2025/05/31/20:02:26,' + \
                           '2025/05/31/21:07:33~2025/05/31/21:07:50,' + \
                           '2025/05/31/21:48:18~2025/05/31/21:48:27')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24,25',
                 timerange='2025/05/31/20:12:57~2025/05/31/20:13:13')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26',
                 timerange='2025/05/31/21:42:20~2025/05/31/21:42:25')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27',
                 timerange='2025/05/31/20:01:37~2025/05/31/20:01:44,' + \
                           '2025/05/31/20:02:13~2025/05/31/20:02:26')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='28',
                 timerange='2025/05/31/20:17:42~2025/05/31/20:17:55')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/05/31/21:29:12~2025/05/31/21:29:28')



    elif EB == 'X12_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,11:9.457~9.481GHz,' + \
                     '28:11.63~11.65GHz,29:11.64~11.75GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/01/21:03:28~2025/06/01/21:03:30,' + \
                           '2025/06/01/21:28:06~2025/06/01/21:28:10')

        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 uvrange='0~300m')

        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 field='IRAS_04414', uvrange='0~550m')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/01/20:00:00~2025/06/01/20:21:20,' + \
                           '2025/06/01/20:27:04~2025/06/01/21:03:30,' + \
                           '2025/06/01/21:18:00~2025/06/01/21:24:11')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='28,29',
                 timerange='2025/06/01/21:06:15~2025/06/01/21:06:30,' + \
                           '2025/06/01/21:38:54~2025/06/01/21:39:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/01/21:24:41~2025/06/01/21:25:10')


    elif EB == 'X02_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,11:9.457~9.481GHz,' + \
                     '28:11.56~11.57GHz;11.625~11.650GHz,29:11.64~11.75GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False, uvrange='0~100m')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/03/22:17:50~2025/06/03/22:21:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='1,2,25~31',
                 timerange='2025/06/03/20:57:10~2025/06/03/20:59:43')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~14',
                 timerange='2025/06/03/20:44:12~2025/06/03/21:03:30,' + \
                           '2025/06/03/22:20:00~2025/06/03/22:30:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/03/20:32:00~2025/06/03/20:41:00,' + \
                           '2025/06/03/20:43:54~2025/06/03/20:43:57,' + \
                           '2025/06/03/21:08:40~2025/06/03/21:10:30,' + \
                           '2025/06/03/21:37:28~2025/06/03/21:38:00,' + \
                           '2025/06/03/21:40:24~2025/06/03/21:41:12')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='13',
                 timerange='2025/06/03/21:04:52~2025/06/03/21:08:15,' + \
                           '2025/06/03/20:36:28~2025/06/03/20:37:10,' + \
                           '2025/06/03/20:43:54~2025/06/03/20:43:57')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='15,16',
                 timerange='2025/06/03/20:44:12~2025/06/03/21:03:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24',
                 timerange='2025/06/03/20:22:45~2025/06/03/20:22:48')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/03/20:39:22~2025/06/03/20:39:25,' + \
                           '2025/06/03/21:21:03~2025/06/03/21:21:25')


    elif EB == 'X10_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~7.990GHz,10:9.325~12GHz,11:9.458~9.479GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/06/19:44:52~2025/06/06/19:44:53,' + \
                           '2025/06/06/20:09:28~2025/06/06/20:09:29,' + \
                           '2025/06/06/20:32:43~2025/06/06/20:32:45,' + \
                           '2025/06/06/20:51:40~2025/06/06/20:51:41,' + \
                           '2025/06/06/21:05:27~2025/06/06/21:05:29,' + \
                           '2025/06/06/21:23:07~2025/06/06/21:23:08')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='22~31',
                 timerange='2025/06/06/19:44:40~2025/06/06/19:44:52')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/06/06/19:46:34~2025/06/06/19:46:35')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/06/06/19:47:04~2025/06/06/19:47:27')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/06/06/19:49:31~2025/06/06/19:49:54')


    elif EB == 'X01_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~7.990GHz,10:9.325~9.344GHz;9.355~9.380GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/06/07/19:45:41~2025/06/07/19:46:04,' + \
                           '2025/06/07/21:07:27~2025/06/07/21:07:40')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/07/19:48:10~2025/06/07/19:48:28')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='4~7',
                 timerange='2025/06/07/19:48:50~2025/06/07/19:49:38')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~14',
                 timerange='2025/06/07/19:48:50~2025/06/07/19:49:38,' + \
                           '2025/06/07/19:52:10~2025/06/07/19:52:52,' + \
                           '2025/06/07/19:57:20~2025/06/07/19:58:20,' + \
                           '2025/06/07/20:01:57~2025/06/07/20:02:10')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='30~31',
                 timerange='2025/06/07/21:01:10~2025/06/07/21:01:12,' + \
                           '2025/06/07/21:03:30~2025/06/07/21:03:50')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='23,27,30,31',
                 timerange='2025/06/07/19:57:06~2025/06/07/19:57:24,' + \
                           '2025/06/07/20:00:09~2025/06/07/20:00:25')


    elif EB == 'X07_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,11:9.457~9.481GHz,' + \
                     '28:11.56~11.57GHz;11.625~11.650GHz,29:11.64~11.75GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/08/20:27:24~2025/06/08/20:28:41,' + \
                           '2025/06/08/20:46:22~2025/06/08/20:46:26,' + \
                           '2025/06/08/21:01:25~2025/06/08/21:01:27,' + \
                           '2025/06/08/22:16:20~2025/06/08/22:16:25')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/08/20:34:34~2025/06/08/20:39:50,' + \
                           '2025/06/08/20:51:00~2025/06/08/21:01:00,' + \
                           '2025/06/08/21:24:00~2025/06/08/21:34:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23,27',
                 timerange='2025/06/08/21:30:03~2025/06/08/21:30:10,' + \
                           '2025/06/08/22:12:15~2025/06/08/22:12:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/08/20:53:38~2025/06/08/20:54:00')


    elif EB == 'X08_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~7.990GHz,10:9.325~12GHz,11:9.457~9.481GHz,' + \
                     '28:11.63~11.65GHz,29:11.64~11.75GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/10/18:58:52~2025/06/10/18:58:53,' + \
                           '2025/06/10/19:01:54~2025/06/10/19:02:08,' + \
                           '2025/06/10/19:12:40~2025/06/10/19:12:42,' + \
                           '2025/06/10/19:31:37~2025/06/10/19:31:38,' + \
                           '2025/06/10/19:45:20~2025/06/10/19:45:30,' + \
                           '2025/06/10/20:12:34~2025/06/10/20:12:35,' + \
                           '2025/06/10/20:26:21~2025/06/10/20:26:25')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='3',
                 timerange='2025/06/10/20:23:40~2025/06/10/20:23:56')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~15',
                 timerange='2025/06/10/18:40:00~2025/06/10/18:41:20,' + \
                           '2025/06/10/19:03:30~2025/06/10/19:08:00,' + \
                           '2025/06/10/19:19:00~2025/06/10/19:23:00,' + \
                           '2025/06/10/19:26:05~2025/06/10/19:26:13,' + \
                           '2025/06/10/19:28:41~2025/06/10/19:29:16,' + \
                           '2025/06/10/19:12:00~2025/06/10/19:32:40,' + \
                           '2025/06/10/19:34:56~2025/06/10/19:35:23,' + \
                           '2025/06/10/19:35:36~2025/06/10/19:36:16,' + \
                           '2025/06/10/19:44:00~2025/06/10/19:54:00,' + \
                           '2025/06/10/19:54:40~2025/06/10/19:58:00,' + \
                           '2025/06/10/19:59:40~2025/06/10/20:00:42,' + \
                           '2025/06/10/20:01:34~2025/06/10/20:01:41,' + \
                           '2025/06/10/20:27:40~2025/06/10/20:28:16,' + \
                           '2025/06/10/20:28:34~2025/06/10/20:28:36,' + \
                           '2025/06/10/20:33:30~2025/06/10/20:38:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='12~13',
                 timerange='2025/06/10/18:41:34~2025/06/10/18:41:45,' + \
                           '2025/06/10/19:00:10~2025/06/10/19:02:10,' + \
                           '2025/06/10/19:34:47~2025/06/10/19:36:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='13~15',
                 timerange='2025/06/10/18:40:00~2025/06/10/19:12:00,' + \
                           '2025/06/10/19:38:58~2025/06/10/19:38:59')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/06/10/19:26:28~2025/06/10/19:26:50,' + \
                           '2025/06/10/19:28:54~2025/06/10/19:29:22')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/10/20:42:40~2025/06/10/20:42:58,' + \
                           '2025/06/10/20:45:07~2025/06/10/20:45:20')


    elif EB == 'X05_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.427~9.433GHz;9.457~9.481GHz,' + \
                     '20:10.579~10.583GHz,' + \
                     '21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/06/13/18:42:37~2025/06/13/18:42:38,' + \
                           '2025/06/13/18:50:52~2025/06/13/18:50:53')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='10~11',
                 timerange='2025/06/13/18:32:00~2025/06/13/18:39:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='10~14',
                 timerange='2025/06/13/20:35:00~2025/06/13/20:39:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/06/13/19:12:00~2025/06/13/19:12:35')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23,31',
                 timerange='2025/06/13/20:00:56~2025/06/13/20:01:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26',
                 timerange='2025/06/13/20:23:40~2025/06/13/20:23:41')


    elif EB == 'X14_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.427~9.433GHz;9.457~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False, uvrange='0~200m')

        flagdata(vis=msfile, mode='manual', flagbackup=False, uvrange='0~500m',
                 field='CQ_Tau,MWC_758')

        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/06/13/21:24:50~2025/06/13/21:25:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='10~14',
                 timerange='2025/06/13/21:04:00~2025/06/13/21:25:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='18~24',
                 timerange='2025/06/13/21:13:36~2025/06/13/21:14:00,' + \
                           '2025/06/13/21:19:48~2025/06/13/21:20:04')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27~28',
                 timerange='2025/06/13/22:17:38~2025/06/13/22:17:42')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/13/22:27:54~2025/06/13/22:28:10,' + \
                           '2025/06/13/22:30:08~2025/06/13/22:30:28,' + \
                           '2025/06/13/22:32:30~2025/06/13/22:32:36')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/13/21:49:40~2025/06/13/21:50:42,' + \
                           '2025/06/13/21:55:30~2025/06/13/22:14:00,' + \
                           '2025/06/13/22:21:00~2025/06/13/22:41:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='30',
                 timerange='2025/06/13/22:25:46~2025/06/13/22:25:47')


    elif EB == 'X04_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.427~9.433GHz;9.457~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/14/21:08:57~2025/06/14/21:09:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/06/14/20:55:24~2025/06/14/20:55:44,' + \
                           '2025/06/14/21:40:30~2025/06/14/21:40:42')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27~29',
                 timerange='2025/06/14/21:29:00~2025/06/14/21:29:15')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/14/20:27:41~2025/06/14/20:28:00,' + \
                           '2025/06/14/21:40:42~2025/06/14/21:41:04')


    elif EB == 'X06_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/15/16:00:18~2025/06/15/16:00:22,' + \
                           '2025/06/15/16:19:15~2025/06/15/16:19:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='13',
                 timerange='2025/06/15/16:51:30~2025/06/15/16:52:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24',
                 timerange='2025/06/15/15:21:10~2025/06/15/15:21:41')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='28',
                 timerange='2025/06/15/16:39:49~2025/06/15/16:39:53')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/06/15/15:41:14~2025/06/15/15:41:32,' + \
                           '2025/06/15/16:31:55~2025/06/15/16:32:15,' + \
                           '2025/06/15/16:34:15~2025/06/15/16:34:35,' + \
                           '2025/06/15/16:36:35~2025/06/15/16:36:50,' + \
                           '2025/06/15/16:41:24~2025/06/15/16:41:30,' + \
                           '2025/06/15/16:43:40~2025/06/15/16:44:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27~31',
                 timerange='2025/06/15/15:21:20~2025/06/15/15:21:36,' + \
                           '2025/06/15/15:30:38~2025/06/15/15:31:00,' + \
                           '2025/06/15/16:49:27~2025/06/15/16:49:44')


    elif EB == 'X09_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/15/18:42:25~2025/06/15/18:42:27,' + \
                           '2025/06/15/19:01:22~2025/06/15/19:01:28,' + \
                           '2025/06/15/19:15:10~2025/06/15/19:15:11,' + \
                           '2025/06/15/19:57:25~2025/06/15/19:57:26,' + \
                           '2025/06/15/20:29:05~2025/06/15/20:30:26')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/15/18:51:40~2025/06/15/18:54:00,' + \
                           '2025/06/15/19:04:15~2025/06/15/19:06:20,' + \
                           '2025/06/15/19:34:00~2025/06/15/19:52:40,' + \
                           '2025/06/15/20:20:00~2025/06/15/20:45:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/06/15/19:02:08~2025/06/15/19:02:36,' + \
                           '2025/06/15/19:04:30~2025/06/15/19:05:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/06/15/19:26:34~2025/06/15/19:26:35')



    elif EB == 'X13_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/19/13:26:37~2025/06/19/13:26:38,' + \
                           '2025/06/19/14:14:27~2025/06/19/14:14:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/06/19/13:29:45~2025/06/19/13:30:05,' + \
                           '2025/06/19/13:32:03~2025/06/19/13:32:18,' + \
                           '2025/06/19/14:44:26~2025/06/19/14:44:45,' + \
                           '2025/06/19/14:49:32~2025/06/19/14:49:42')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27~29',
                 timerange='2025/06/19/13:20:16~2025/06/19/13:20:17,' + \
                           '2025/06/19/14:42:04~2025/06/19/14:52:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/19/13:57:00~2025/06/19/13:57:15')


    elif EB == 'X03_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/21/19:56:19~2025/06/21/19:56:20,' + \
                           '2025/06/21/21:38:46~2025/06/21/21:38:74')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/21/19:42:00~2025/06/21/19:49:25')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='16~18',
                 timerange='2025/06/21/21:38:45~2025/06/21/21:38:48')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/06/21/19:55:18~2025/06/21/19:55:24,' + \
                           '2025/06/21/19:59:05~2025/06/21/19:59:15,' + \
                           '2025/06/21/20:53:45~2025/06/21/20:54:03')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/06/21/19:52:00~2025/06/21/19:52:20,' + \
                           '2025/06/21/19:54:24~2025/06/21/19:54:52,' + \
                           '2025/06/21/21:09:44~2025/06/21/21:09:56,' + \
                           '2025/06/21/21:12:04~2025/06/21/21:12:25')


    elif EB == 'X02_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/22/16:15:40~2025/06/22/16:15:42')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/22/15:35:35~2025/06/22/15:36:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='15',
                 timerange='2025/06/22/16:12:35~2025/06/22/16:12:50')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='16~22',
                 timerange='2025/06/22/15:57:30~2025/06/22/15:57:33,' + \
                           '2025/06/22/16:07:30~2025/06/22/16:07:33')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='21~31',
                 timerange='2025/06/22/15:40:20~2025/06/22/15:40:38')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/06/22/14:52:00~2025/06/22/14:52:15,' + \
                           '2025/06/22/16:04:30~2025/06/22/16:04:56')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='25~31',
                 timerange='2025/06/22/15:57:30~2025/06/22/15:57:34,' + \
                           '2025/06/22/16:07:31~2025/06/22/16:07:33')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/06/22/16:20:40~2025/06/22/16:20:50')


    elif EB == 'X14_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/24/14:50:15~2025/06/24/14:50:18,' + \
                           '2025/06/24/15:05:01~2025/06/24/15:05:02,' + \
                           '2025/06/24/15:14:31~2025/06/24/15:14:32')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/06/24/13:31:00~2025/06/24/13:38:00,' + \
                           '2025/06/24/14:22:30~2025/06/24/14:31:50,' + \
                           '2025/06/24/15:12:45~2025/06/24/15:12:47')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11~16',
                 timerange='2025/06/24/15:15:30~2025/06/24/15:24:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23',
                 timerange='2025/06/24/15:16:43~2025/06/24/15:16:50')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24',
                 timerange='2025/06/24/14:21:55~2025/06/24/14:22:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='28~29',
                 timerange='2025/06/24/13:48:10~2025/06/24/13:48:38,' + \
                           '2025/06/24/14:11:32~2025/06/24/14:11:44,' + \
                           '2025/06/24/15:16:15~2025/06/24/15:16:17')


    elif EB == 'X07_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/27/13:12:18~2025/06/27/13:12:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/06/27/12:55:55~2025/06/27/12:56:11')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27~29',
                 timerange='2025/06/27/14:21:12~2025/06/27/14:21:25,' + \
                           '2025/06/27/14:16:11~2025/06/27/14:16:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/06/27/14:54:22~2025/06/27/14:54:35')



    elif EB == 'X12_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/07/24/12:29:55~2025/07/24/12:29:56,' + \
                           '2025/07/24/13:12:58~2025/07/24/13:13:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='21~25',
                 timerange='2025/07/24/12:09:04~2025/07/24/12:09:28')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24',
                 timerange='2025/07/24/11:58:43~2025/07/24/11:58:48,' + \
                           '2025/07/24/12:08:15~2025/07/24/12:08:29')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/07/24/11:17:19~2025/07/24/11:17:26,' + \
                           '2025/07/24/12:01:00~2025/07/24/12:01:18,' + \
                           '2025/07/24/13:20:15~2025/07/24/13:20:36,' + \
                           '2025/07/24/13:22:42~2025/07/24/13:22:50')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26',
                 timerange='2025/07/24/11:38:28~2025/07/24/11:38:42')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='25~31',
                 timerange='2025/07/24/13:18:39~2025/07/24/13:18:47')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='25~28',
                 timerange='2025/07/24/12:03:33~2025/07/24/12:03:39,' + \
                           '2025/07/24/12:23:36~2025/07/24/12:23:51')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='30',
                 timerange='2025/07/24/11:36:40~2025/07/24/11:37:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/07/24/11:17:21~2025/07/24/11:17:27')


    elif EB == 'X18_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/08/03/17:05:35~2025/08/03/17:05:40,' + \
                           '2025/08/03/17:47:50~2025/08/03/17:47:55,' + \
                           '2025/08/03/18:02:45~2025/08/03/18:02:48,' + \
                           '2025/08/03/18:12:25~2025/08/03/18:12:27,' + \
                           '2025/08/03/18:22:12~2025/08/03/18:22:15')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='22',
                 timerange='2025/08/03/16:56:10~2025/08/03/16:56:11')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/08/03/17:05:30~2025/08/03/17:25:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23',
                 timerange='2025/08/03/17:40:58~2025/08/03/17:41:12')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27',
                 timerange='2025/08/03/17:20:12~2025/08/03/17:20:17')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/08/03/17:30:30~2025/08/03/17:31:00,' + \
                           '2025/08/03/18:15:16~2025/08/03/18:15:26,' + \
                           '2025/08/03/18:17:24~2025/08/03/18:17:44,' + \
                           '2025/08/03/18:19:45~2025/08/03/18:19:56')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/08/03/17:13:30~2025/08/03/17:13:32,' + \
                           '2025/08/03/17:20:10~2025/08/03/17:20:18,' + \
                           '2025/08/03/17:41:00~2025/08/03/17:41:07')


    elif EB == 'X15_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/08/05/09:48:30~2025/08/05/09:48:33,' + \
                           '2025/08/05/10:29:28~2025/08/05/10:29:30,' + \
                           '2025/08/05/11:37:06~2025/08/05/11:38:27')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='16,31',
                 timerange='2025/08/05/09:49:40~2025/08/05/09:49:41')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='22',
                 timerange='2025/08/05/11:24:55~2025/08/05/11:25:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24',
                 timerange='2025/08/05/09:45:10~2025/08/05/09:45:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~29',
                 timerange='2025/08/05/09:49:34~2025/08/05/09:49:50,' + \
                           '2025/08/05/11:08:13~2025/08/05/11:08:21,' + \
                           '2025/08/05/11:10:40~2025/08/05/11:10:50')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='28~29',
                 timerange='2025/08/05/10:23:19~2025/08/05/10:23:30')


    elif EB == 'X16_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/08/05/16:40:30~2025/08/05/16:40:32,' + \
                           '2025/08/05/16:59:26~2025/08/05/16:59:30,' + \
                           '2025/08/05/17:48:10~2025/08/05/17:49:30,' + \
                           '2025/08/05/18:31:42~2025/08/05/18:31:44')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/08/05/17:30:20~2025/08/05/17:32:40,' + \
                           '2025/08/05/17:39:00~2025/08/05/18:26:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='13',
                 timerange='2025/08/05/16:43:55~2025/08/05/16:43:56')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='14',
                 timerange='2025/08/05/16:44:34~2025/08/05/16:44:42,' + \
                           '2025/08/05/16:37:48~2025/08/05/16:39:14,' + \
                           '2025/08/05/17:06:00~2025/08/05/17:06:12,' + \
                           '2025/08/05/17:11:27~2025/08/05/17:11:32,' + \
                           '2025/08/05/17:55:44~2025/08/05/17:55:48')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='13~14',
                 timerange='2025/08/05/17:19:50~2025/08/05/17:21:12')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='21~31',
                 timerange='2025/08/05/16:36:12~2025/08/05/16:36:28')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27',
                 timerange='2025/08/05/17:22:45~2025/08/05/17:22:47,' + \
                           '2025/08/05/17:30:46~2025/08/05/17:30:50')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/08/05/17:26:15~2025/08/05/17:26:30,' + \
                           '2025/08/05/18:14:52~2025/08/05/18:15:09')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/08/05/18:17:13~2025/08/05/18:17:21')


    elif EB == 'X16_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/08/09/17:10:10~2025/08/09/17:10:15')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='6~15',
                 timerange='2025/08/09/17:27:28~2025/08/09/17:27:30,' + \
                           '2025/08/09/17:29:43~2025/08/09/17:29:45,' + \
                           '2025/08/09/17:30:36~2025/08/09/17:59:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='7',
                 timerange='2025/08/09/17:28:35~2025/08/09/17:28:40')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='8',
                 timerange='2025/08/09/17:30:36~2025/08/09/17:53:10')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9',
                 timerange='2025/08/09/17:29:15~2025/08/09/17:29:18')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='10',
                 timerange='2025/08/09/17:09:00~2025/08/09/17:17:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11~14',
                 timerange='2025/08/09/16:57:16~2025/08/09/17:19:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='12~13',
                 timerange='2025/08/09/17:19:20~2025/08/09/17:21:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='13~14',
                 timerange='2025/08/09/18:00:00~2025/08/09/18:01:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='15',
                 timerange='2025/08/09/17:30:19~2025/08/09/17:30:26')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27~31',
                 timerange='2025/08/09/17:04:34~2025/08/09/17:04:42,' + \
                           '2025/08/09/17:06:30~2025/08/09/17:06:44')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='29~31',
                 timerange='2025/08/09/17:03:02~2025/08/09/17:03:12,' + \
                           '2025/08/09/17:05:20~2025/08/09/17:05:40,' + \
                           '2025/08/09/17:07:48~2025/08/09/17:08:00,' + \
                           '2025/08/09/17:53:26~2025/08/09/17:53:36,' + \
                           '2025/08/09/17:55:42~2025/08/09/17:55:55,' + \
                           '2025/08/09/18:11:00~2025/08/09/18:11:40')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='30~31',
                 timerange='2025/08/09/17:53:26~2025/08/09/17:53:42,' + \
                           '2025/08/09/17:55:44~2025/08/09/17:56:00')


    elif EB == 'X17_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='0:0~8.010GHz,10:9.325~12GHz,' + \
                     '11:9.385~9.413GHz;9.427~9.433GHz;9.451~9.481GHz,' + \
                     '20:10.579~10.583GHz,21:10.725~10.740GHz,' + \
                     '28:11.557~11.565GHz;11.605~11.640GHz,' + \
                     '29:11.68~11.74GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/08/10/16:12:35~2025/08/10/16:14:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/08/10/14:54:30~2025/08/10/15:01:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='21~26,31',
                 timerange='2025/08/10/14:50:22~2025/08/10/14:50:29')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26',
                 timerange='2025/08/10/15:00:40~2025/08/10/15:01:10')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='28~29',
                 timerange='2025/08/10/15:15:50~2025/08/10/15:15:54')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23~31',
                 timerange='2025/08/10/15:44:24~2025/08/10/15:44:46')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24,27',
                 timerange='2025/08/10/15:42:00~2025/08/10/15:42:08,' + \
                           '2025/08/10/15:46:54~2025/08/10/15:47:07,' + \
                           '2025/08/10/16:38:08~2025/08/10/16:38:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='31',
                 timerange='2025/08/10/15:42:05~2025/08/10/15:42:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='25~31',
                 timerange='2025/08/10/15:51:00~2025/08/10/15:51:12,' + \
                           '2025/08/10/16:06:05~2025/08/10/16:06:22')


    elif EB == 'U02_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='40:12.597~12.605GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='0',
                 timerange='2025/05/25/16:30:45~2025/05/25/16:30:57')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='2',
                 timerange='2025/05/25/16:38:19~2025/05/25/16:38:41')

        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/05/25/16:09:37~2025/05/25/16:09:38,' + \
                           '2025/05/25/16:29:30~2025/05/25/16:32:20,' + \
                           '2025/05/25/17:12:25~2025/05/25/17:12:26')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9',
                 timerange='2025/05/25/15:57:34~2025/05/25/15:57:35')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~12',
                 timerange='2025/05/25/16:08:12~2025/05/25/16:08:14,' + \
                           '2025/05/25/16:18:19~2025/05/25/16:18:20,' + \
                           '2025/05/25/16:45:22~2025/05/25/16:45:26,' + \
                           '2025/05/25/16:50:28~2025/05/25/16:50:29,' + \
                           '2025/05/25/17:23:19~2025/05/25/17:23:23')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='10~11',
                 timerange='2025/05/25/16:09:37~2025/05/25/16:09:38,' + \
                           '2025/05/25/17:48:10~2025/05/25/17:48:12')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/05/25/17:59:40~2025/05/25/17:59:41')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~38',
                 timerange='2025/05/25/17:23:19~2025/05/25/17:23:25')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='39~41',
                 timerange='2025/05/25/16:13:19~2025/05/25/16:13:28')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='38,40',
                 timerange='2025/05/25/15:57:33~2025/05/25/15:58:12,' + \
                           '2025/05/25/16:05:49~2025/05/25/16:05:50,' + \
                           '2025/05/25/16:21:43~2025/05/25/16:21:44,' + \
                           '2025/05/25/16:23:32~2025/05/25/16:23:45,' + \
                           '2025/05/25/16:42:34~2025/05/25/16:42:41,' + \
                           '2025/05/25/16:45:19~2025/05/25/16:45:33,' + \
                           '2025/05/25/16:47:10~2025/05/25/16:47:26,' + \
                           '2025/05/25/16:49:42~2025/05/25/16:49:48,' + \
                           '2025/05/25/17:23:19~2025/05/25/17:23:24,' + \
                           '2025/05/25/17:50:25~2025/05/25/17:50:41,' + \
                           '2025/05/25/17:56:43~2025/05/25/17:56:56')


    if EB == 'U04_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 spw='27:14.023~14.031GHz;14.033~14.041GHz,' + \
                     '30:14.389~14.401GHz')

        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/05/25/20:15:00~2025/05/25/20:15:02,' + \
                           '2025/05/25/20:21:06~2025/05/25/20:21:10')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24,47',
                 timerange='2025/05/25/19:36:00~2025/05/25/19:46:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26~27',
                 timerange='2025/05/25/19:27:28~2025/05/25/19:43:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='38~40',
                 timerange='2025/05/25/18:36:30~2025/05/25/18:37:30,' + \
                           '2025/05/25/18:45:40~2025/05/25/18:45:49')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='47',
                 timerange='2025/05/25/19:34:28~2025/05/25/19:34:32,' + \
                           '2025/05/25/19:35:00~2025/05/25/19:35:10')


    if EB == 'U07_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/09/14:37:30~2025/06/09/14:37:35,' + \
                           '2025/06/09/15:25:52~2025/06/09/15:25:54,' + \
                           '2025/06/09/16:19:37~2025/06/09/16:19:38,' + \
                           '2025/06/09/16:25:49~2025/06/09/16:25:50,' + \
                           '2025/06/09/16:33:28~2025/06/09/16:33:29')
                           
        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/06/09/14:46:18~2025/06/09/14:46:20,' + \
                           '2025/06/09/15:11:15~2025/06/09/15:11:20,' + \
                           '2025/06/09/15:15:19~2025/06/09/15:15:20,' + \
                           '2025/06/09/15:16:20~2025/06/09/15:16:25,' + \
                           '2025/06/09/15:29:25~2025/06/09/15:29:26,' + \
                           '2025/06/09/15:29:43~2025/06/09/15:29:44,' + \
                           '2025/06/09/16:01:48~2025/06/09/16:01:52,' + \
                           '2025/06/09/16:03:42~2025/06/09/16:03:48,' + \
                           '2025/06/09/16:35:00~2025/06/09/16:35:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~39',
                 timerange='2025/06/09/14:37:36~2025/06/09/14:37:45,' + \
                           '2025/06/09/14:40:30~2025/06/09/14:40:32,' + \
                           '2025/06/09/14:46:18~2025/06/09/14:46:20,' + \
                           '2025/06/09/14:50:28~2025/06/09/14:50:30,' + \
                           '2025/06/09/15:29:40~2025/06/09/15:29:48,' + \
                           '2025/06/09/16:01:45~2025/06/09/16:01:52,' + \
                           '2025/06/09/16:03:44~2025/06/09/16:03:48,' + \
                           '2025/06/09/16:05:42~2025/06/09/16:05:44')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40',
                 timerange='2025/06/09/14:37:36~2025/06/09/14:37:45,' + \
                           '2025/06/09/14:40:30~2025/06/09/14:40:32,' + \
                           '2025/06/09/14:41:55~2025/06/09/14:41:56,' + \
                           '2025/06/09/15:11:35~2025/06/09/15:12:15,' + \
                           '2025/06/09/16:21:42~2025/06/09/16:21:48,' + \
                           '2025/06/09/16:28:42~2025/06/09/16:28:45,' + \
                           '2025/06/09/16:36:10~2025/06/09/16:36:12,' + \
                           '2025/06/09/16:37:27~2025/06/09/16:37:40,' + \
                           '2025/06/09/16:41:05~2025/06/09/16:41:12')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40~43',
                 timerange='2025/06/09/15:29:40~2025/06/09/15:29:48,' + \
                           '2025/06/09/16:01:45~2025/06/09/16:01:52')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='47',
                 timerange='2025/06/09/16:19:30~2025/06/09/16:20:10')


    if EB == 'U08_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/06/16/13:55:48~2025/06/16/13:55:50,' + \
                           '2025/06/16/14:04:55~2025/06/16/14:05:00,' + \
                           '2025/06/16/14:18:22~2025/06/16/14:18:24,' + \
                           '2025/06/16/14:29:10~2025/06/16/14:29:11,' + \
                           '2025/06/16/14:32:18~2025/06/16/14:32:20,' + \
                           '2025/06/16/14:51:48~2025/06/16/14:51:50,' + \
                           '2025/06/16/15:16:40~2025/06/16/15:16:45')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='10~11',
                 timerange='2025/06/16/13:47:07~2025/06/16/13:47:08,' + \
                           '2025/06/16/13:57:27~2025/06/16/13:57:35,' + \
                           '2025/06/16/14:27:40~2025/06/16/14:27:41,' + \
                           '2025/06/16/15:34:09~2025/06/16/15:34:18,' + \
                           '2025/06/16/15:31:16~2025/06/16/15:41:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~42',
                 timerange='2025/06/16/13:40:52~2025/06/16/13:41:02,' + \
                           '2025/06/16/13:43:55~2025/06/16/13:43:56,' + \
                           '2025/06/16/13:47:07~2025/06/16/13:47:08,' + \
                           '2025/06/16/13:50:18~2025/06/16/13:50:28,' + \
                           '2025/06/16/13:51:34~2025/06/16/13:51:36,' + \
                           '2025/06/16/13:59:01~2025/06/16/13:59:02,' + \
                           '2025/06/16/14:13:32~2025/06/16/14:13:42,' + \
                           '2025/06/16/14:18:22~2025/06/16/14:18:23,' + \
                           '2025/06/16/14:29:10~2025/06/16/14:29:11,' + \
                           '2025/06/16/14:32:19~2025/06/16/14:32:20,' + \
                           '2025/06/16/14:32:34~2025/06/16/14:32:40,' + \
                           '2025/06/16/15:16:40~2025/06/16/15:16:44,' + \
                           '2025/06/16/15:34:16~2025/06/16/15:34:17')


    if EB == 'U03_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/06/20/14:46:34~2025/06/20/14:46:36,' + \
                           '2025/06/20/15:21:52~2025/06/20/15:21:53,' + \
                           '2025/06/20/15:47:19~2025/06/20/15:47:20,' + \
                           '2025/06/20/16:29:07~2025/06/20/16:29:08')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/06/20/14:37:22~2025/06/20/14:37:23,' + \
                           '2025/06/20/14:42:19~2025/06/20/14:42:20,' + \
                           '2025/06/20/15:13:04~2025/06/20/15:13:05,' + \
                           '2025/06/20/15:32:40~2025/06/20/15:32:41,' + \
                           '2025/06/20/16:27:13~2025/06/20/16:27:14')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24,26',
                 timerange='2025/06/20/15:08:36~2025/06/20/15:14:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='30',
                 timerange='2025/06/20/15:46:22~2025/06/20/15:46:29')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/06/20/14:39:04~2025/06/20/14:39:05,' + \
                           '2025/06/20/14:42:16~2025/06/20/14:42:23,' + \
                           '2025/06/20/15:32:40~2025/06/20/15:32:41,' + \
                           '2025/06/20/16:07:34~2025/06/20/16:07:35,' + \
                           '2025/06/20/16:18:40~2025/06/20/16:18:41,' + \
                           '2025/06/20/16:25:07~2025/06/20/16:25:08')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40',
                 timerange='2025/06/20/15:08:10~2025/06/20/15:09:00,' + \
                           '2025/06/20/16:05:04~2025/06/20/16:05:12,' + \
                           '2025/06/20/16:27:25~2025/06/20/16:27:26')


    if EB == 'U03_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/06/21/13:47:10~2025/06/21/13:47:12,' + \
                           '2025/06/21/13:54:28~2025/06/21/13:54:29,' + \
                           '2025/06/21/14:21:10~2025/06/21/14:21:11,' + \
                           '2025/06/21/14:27:10~2025/06/21/14:27:11')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='6~9,12',
                 timerange='2025/06/21/13:40:40~2025/06/21/13:40:41,' + \
                           '2025/06/21/14:34:13~2025/06/21/14:34:14')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/06/21/13:33:49~2025/06/21/13:33:53,' + \
                           '2025/06/21/13:36:00~2025/06/21/13:36:05,' + \
                           '2025/06/21/13:40:28~2025/06/21/13:40:29,' + \
                           '2025/06/21/13:40:40~2025/06/21/13:40:44,' + \
                           '2025/06/21/13:55:34~2025/06/21/13:55:38,' + \
                           '2025/06/21/13:58:34~2025/06/21/13:58:38,' + \
                           '2025/06/21/14:00:16~2025/06/21/14:00:23,' + \
                           '2025/06/21/14:14:28~2025/06/21/14:14:30,' + \
                           '2025/06/21/14:17:13~2025/06/21/14:17:14,' + \
                           '2025/06/21/14:25:55~2025/06/21/14:25:56,' + \
                           '2025/06/21/14:29:00~2025/06/21/14:29:10,' + \
                           '2025/06/21/14:34:10~2025/06/21/14:34:14,' + \
                           '2025/06/21/14:50:00~2025/06/21/14:50:15')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/06/21/13:33:49~2025/06/21/13:33:50,' + \
                           '2025/06/21/13:36:00~2025/06/21/13:36:15,' + \
                           '2025/06/21/13:40:40~2025/06/21/13:40:44,' + \
                           '2025/06/21/13:42:16~2025/06/21/13:42:20,' + \
                           '2025/06/21/13:58:34~2025/06/21/13:58:40,' + \
                           '2025/06/21/14:25:54~2025/06/21/14:26:00,' + \
                           '2025/06/21/14:29:01~2025/06/21/14:29:05,' + \
                           '2025/06/21/14:34:13~2025/06/21/14:34:14,' + \
                           '2025/06/21/14:49:58~2025/06/21/14:50:14,' + \
                           '2025/06/21/15:15:20~2025/06/21/15:15:50,' + \
                           '2025/06/21/15:22:16~2025/06/21/15:22:17,' + \
                           '2025/06/21/15:32:28~2025/06/21/15:32:41')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40~41',
                 timerange='2025/06/21/13:36:52~2025/06/21/13:36:56,' + \
                           '2025/06/21/13:55:34~2025/06/21/13:55:36,' + \
                           '2025/06/21/14:30:06~2025/06/21/14:30:08,' + \
                           '2025/06/21/15:01:19~2025/06/21/15:01:24,' + \
                           '2025/06/21/15:30:15~2025/06/21/15:30:26,' + \
                           '2025/06/21/15:34:52~2025/06/21/15:35:03')


    if EB == 'U02_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/07/04/12:49:37~2025/07/04/12:49:38,' + \
                           '2025/07/04/12:57:01~2025/07/04/12:57:02,' + \
                           '2025/07/04/13:04:25~2025/07/04/13:04:26')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='7~9',
                 timerange='2025/07/04/13:50:04~2025/07/04/13:50:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/04/12:16:40~2025/07/04/12:16:41,' + \
                           '2025/07/04/12:34:40~2025/07/04/12:34:41,' + \
                           '2025/07/04/12:39:55~2025/07/04/12:39:56,' + \
                           '2025/07/04/12:42:58~2025/07/04/12:43:00,' + \
                           '2025/07/04/12:53:22~2025/07/04/12:53:27,' + \
                           '2025/07/04/12:55:22~2025/07/04/12:55:23,' + \
                           '2025/07/04/13:08:37~2025/07/04/13:08:38,' + \
                           '2025/07/04/13:34:13~2025/07/04/13:34:14')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='28',
                 timerange='2025/07/04/13:50:06~2025/07/04/13:50:36')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~41',
                 timerange='2025/07/04/12:16:40~2025/07/04/12:16:41,' + \
                           '2025/07/04/12:31:34~2025/07/04/12:31:50,' + \
                           '2025/07/04/12:53:22~2025/07/04/12:53:26,' + \
                           '2025/07/04/13:33:22~2025/07/04/13:33:23,' + \
                           '2025/07/04/13:34:10~2025/07/04/13:34:11,' + \
                           '2025/07/04/13:50:01~2025/07/04/13:50:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='43',
                 timerange='2025/07/04/14:12:55~2025/07/04/14:12:56')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/07/04/12:57:14~2025/07/04/12:57:44,' + \
                           '2025/07/04/12:59:28~2025/07/04/13:00:00,' + \
                           '2025/07/04/14:02:20~2025/07/04/14:03:02')


    if EB == 'U01_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/07/07/12:13:35~2025/07/07/12:13:45,' + \
                           '2025/07/07/12:38:25~2025/07/07/12:38:26,' + \
                           '2025/07/07/13:39:10~2025/07/07/13:39:11,' + \
                           '2025/07/07/12:47:01~2025/07/07/12:47:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/07/12:11:43~2025/07/07/12:11:44,' + \
                           '2025/07/07/12:16:15~2025/07/07/12:16:20,' + \
                           '2025/07/07/12:41:34~2025/07/07/12:41:35,' + \
                           '2025/07/07/12:52:16~2025/07/07/12:52:17,' + \
                           '2025/07/07/13:02:46~2025/07/07/13:02:47,' + \
                           '2025/07/07/13:26:01~2025/07/07/13:26:05,' + \
                           '2025/07/07/13:33:25~2025/07/07/13:33:26,' + \
                           '2025/07/07/13:37:49~2025/07/07/13:37:54,' + \
                           '2025/07/07/13:46:13~2025/07/07/13:46:14')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/07/07/11:51:52~2025/07/07/11:51:53,' + \
                           '2025/07/07/12:11:46~2025/07/07/12:11:47,' + \
                           '2025/07/07/12:16:16~2025/07/07/12:16:20,' + \
                           '2025/07/07/12:17:19~2025/07/07/12:17:26,' + \
                           '2025/07/07/12:50:22~2025/07/07/12:50:26,' + \
                           '2025/07/07/13:02:46~2025/07/07/13:02:50,' + \
                           '2025/07/07/13:04:19~2025/07/07/13:04:26,' + \
                           '2025/07/07/13:14:30~2025/07/07/13:14:35,' + \
                           '2025/07/07/13:33:25~2025/07/07/13:33:30,' + \
                           '2025/07/07/13:36:42~2025/07/07/13:36:56,' + \
                           '2025/07/07/13:37:49~2025/07/07/13:37:56,' + \
                           '2025/07/07/13:44:55~2025/07/07/13:45:17')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='41~43',
                 timerange='2025/07/07/13:02:46~2025/07/07/13:02:50,' + \
                           '2025/07/07/13:14:30~2025/07/07/13:14:35')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/07/07/11:59:40~2025/07/07/11:59:56,' + \
                           '2025/07/07/12:00:19~2025/07/07/12:00:37,' + \
                           '2025/07/07/13:25:08~2025/07/07/13:26:05,' + \
                           '2025/07/07/13:40:40~2025/07/07/13:42:10') 

        flagdata(vis=msfile, mode='quack', quackinterval=3.0, quackmode='beg',
                 quackincrement=True, flagbackup=False)


    if EB == 'U04_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/07/08/16:32:01~2025/07/08/16:32:02,' + \
                           '2025/07/08/16:38:07~2025/07/08/16:38:08')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/08/17:02:07~2025/07/08/17:02:08,' + \
                           '2025/07/08/17:52:19~2025/07/08/17:52:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24',
                 timerange='2025/07/08/16:43:04~2025/07/08/16:43:05,' + \
                           '2025/07/08/16:47:20~2025/07/08/16:48:42,' + \
                           '2025/07/08/16:49:36~2025/07/08/16:49:56')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26~27,47',
                 timerange='2025/07/08/16:36:16~2025/07/08/16:36:20,' + \
                           '2025/07/08/16:40:45~2025/07/08/16:43:40,' + \
                           '2025/07/08/16:44:30~2025/07/08/16:46:00,' + \
                           '2025/07/08/16:47:30~2025/07/08/16:50:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/07/08/17:02:07~2025/07/08/17:02:08,' + \
                           '2025/07/08/17:10:28~2025/07/08/17:10:37,' + \
                           '2025/07/08/17:52:19~2025/07/08/17:52:20,' + \
                           '2025/07/08/17:56:19~2025/07/08/17:56:24,' + \
                           '2025/07/08/18:15:28~2025/07/08/18:15:32,' + \
                           '2025/07/08/18:24:25~2025/07/08/18:24:39,' + \
                           '2025/07/08/18:25:40~2025/07/08/18:25:44')


    if EB == 'U09_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='4~6,8',
                 timerange='2025/07/10/12:54:23~2025/07/10/12:54:23,' + \
                           '2025/07/10/13:16:10~2025/07/10/13:16:11')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='7~8',
                 timerange='2025/07/10/13:16:10~2025/07/10/13:16:11,' + \
                           '2025/07/10/14:38:16~2025/07/10/14:38:17')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/10/12:54:22~2025/07/10/12:54:23,' + \
                           '2025/07/10/12:55:31~2025/07/10/12:55:35,' + \
                           '2025/07/10/13:00:58~2025/07/10/13:01:20,' + \
                           '2025/07/10/13:06:04~2025/07/10/13:06:05,' + \
                           '2025/07/10/13:06:31~2025/07/10/13:06:32,' + \
                           '2025/07/10/13:16:10~2025/07/10/13:16:11,' + \
                           '2025/07/10/13:21:01~2025/07/10/13:21:02,' + \
                           '2025/07/10/13:31:25~2025/07/10/13:31:29,' + \
                           '2025/07/10/13:39:34~2025/07/10/13:39:35,' + \
                           '2025/07/10/14:04:37~2025/07/10/14:04:38,' + \
                           '2025/07/10/14:38:16~2025/07/10/14:38:26')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26~27',
                 timerange='2025/07/10/12:53:00~2025/07/10/12:58:00,' + \
                           '2025/07/10/13:08:00~2025/07/10/13:10:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/07/10/12:54:22~2025/07/10/12:54:23,' + \
                           '2025/07/10/13:01:19~2025/07/10/13:01:20,' + \
                           '2025/07/10/13:13:00~2025/07/10/13:13:30,' + \
                           '2025/07/10/13:16:10~2025/07/10/13:16:11,' + \
                           '2025/07/10/14:30:25~2025/07/10/14:30:26,' + \
                           '2025/07/10/14:38:16~2025/07/10/14:38:17')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40',
                 timerange='2025/07/10/14:19:49~2025/07/10/14:19:50')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='41~42',
                 timerange='2025/07/10/13:16:10~2025/07/10/13:16:11,' + \
                           '2025/07/10/14:38:16~2025/07/10/14:38:17')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='47',
                 timerange='2025/07/10/12:53:30~2025/07/10/12:54:30')


    if EB == 'U05_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/07/13/13:46:25~2025/07/13/13:46:26,' + \
                           '2025/07/13/14:07:07~2025/07/13/14:12:47,' + \
                           '2025/07/13/14:53:46~2025/07/13/14:53:47,' + \
                           '2025/07/13/15:26:18~2025/07/13/15:26:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='8',
                 timerange='2025/07/13/14:28:22~2025/07/13/14:28:24')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/13/13:59:07~2025/07/13/13:59:08,' + \
                           '2025/07/13/13:59:19~2025/07/13/13:59:20,' + \
                           '2025/07/13/14:28:16~2025/07/13/14:28:24,' + \
                           '2025/07/13/14:56:25~2025/07/13/14:56:26,' + \
                           '2025/07/13/14:58:22~2025/07/13/14:58:23,' + \
                           '2025/07/13/15:25:04~2025/07/13/15:25:06')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='27',
                 timerange='2025/07/13/15:29:10~2025/07/13/15:29:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/07/13/13:39:13~2025/07/13/13:39:17,' + \
                           '2025/07/13/13:42:58~2025/07/13/13:43:05,' + \
                           '2025/07/13/13:48:52~2025/07/13/13:48:54,' + \
                           '2025/07/13/13:55:55~2025/07/13/13:55:59,' + \
                           '2025/07/13/13:59:07~2025/07/13/13:59:20,' + \
                           '2025/07/13/14:28:19~2025/07/13/14:28:24,' + \
                           '2025/07/13/14:56:25~2025/07/13/14:56:26,' + \
                           '2025/07/13/14:58:22~2025/07/13/14:58:23,' + \
                           '2025/07/13/15:25:01~2025/07/13/15:25:08,' + \
                           '2025/07/13/15:27:50~2025/07/13/15:28:05,' + \
                           '2025/07/13/15:28:25~2025/07/13/15:28:45,' + \
                           '2025/07/13/15:31:34~2025/07/13/15:31:40,' + \
                           '2025/07/13/15:37:00~2025/07/13/15:37:08')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/07/13/13:54:46~2025/07/13/13:55:23,' + \
                           '2025/07/13/13:58:30~2025/07/13/13:58:35')


    if EB == 'U06_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/07/13/17:15:52~2025/07/13/17:15:53,' + \
                           '2025/07/13/18:24:58~2025/07/13/18:25:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/13/16:29:19~2025/07/13/16:29:20,' + \
                           '2025/07/13/16:39:00~2025/07/13/16:39:05,' + \
                           '2025/07/13/17:37:55~2025/07/13/17:37:56,' + \
                           '2025/07/13/17:44:28~2025/07/13/17:44:35')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/07/13/16:39:01~2025/07/13/16:39:05,' + \
                           '2025/07/13/16:46:30~2025/07/13/16:46:35,' + \
                           '2025/07/13/16:47:10~2025/07/13/16:47:20,' + \
                           '2025/07/13/16:56:04~2025/07/13/16:56:05,' + \
                           '2025/07/13/17:02:37~2025/07/13/17:02:38,' + \
                           '2025/07/13/17:44:31~2025/07/13/17:44:32,' + \
                           '2025/07/13/18:00:19~2025/07/13/18:00:32,' + \
                           '2025/07/13/18:02:47~2025/07/13/18:03:00,' + \
                           '2025/07/13/18:28:30~2025/07/13/18:28:38')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='41',
                 timerange='2025/07/13/16:56:04~2025/07/13/16:56:05')


    if EB == 'U10_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/07/14/13:53:10~2025/07/14/13:53:12,' + \
                           '2025/07/14/14:00:55~2025/07/14/14:00:57,' + \
                           '2025/07/14/14:08:49~2025/07/14/14:08:50,' + \
                           '2025/07/14/14:29:34~2025/07/14/14:29:35,' + \
                           '2025/07/14/14:35:42~2025/07/14/14:35:44')
 
        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='6',
                 timerange='2025/07/14/14:47:04~2025/07/14/14:47:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='7~8',
                 timerange='2025/07/14/14:42:00~2025/07/14/14:42:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/14/13:34:52~2025/07/14/13:34:54,' + \
                           '2025/07/14/13:55:55~2025/07/14/13:55:56,' + \
                           '2025/07/14/14:05:52~2025/07/14/14:05:59,' + \
                           '2025/07/14/14:30:30~2025/07/14/14:30:32,' + \
                           '2025/07/14/14:42:00~2025/07/14/14:42:02,' + \
                           '2025/07/14/14:47:04~2025/07/14/14:47:06')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~43',
                 timerange='2025/07/14/13:33:58~2025/07/14/13:34:05,' + \
                           '2025/07/14/13:55:55~2025/07/14/13:55:56,' + \
                           '2025/07/14/14:40:25~2025/07/14/14:40:26,' + \
                           '2025/07/14/14:42:00~2025/07/14/14:42:02,' + \
                           '2025/07/14/14:47:04~2025/07/14/14:47:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/07/14/14:17:50~2025/07/14/14:18:12,' + \
                           '2025/07/14/14:19:34~2025/07/14/14:19:50')


    if EB == 'U01_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='6~12',
                 timerange='2025/07/18/11:59:07~2025/07/18/11:59:08')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='7~11',
                 timerange='2025/07/18/11:45:18~2025/07/18/11:45:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/18/10:53:46~2025/07/18/10:53:50,' + \
                           '2025/07/18/11:01:13~2025/07/18/11:01:17,' + \
                           '2025/07/18/11:15:01~2025/07/18/11:15:02,' + \
                           '2025/07/18/11:24:04~2025/07/18/11:24:05,' + \
                           '2025/07/18/11:25:43~2025/07/18/11:25:44,' + \
                           '2025/07/18/11:47:52~2025/07/18/11:47:53,' + \
                           '2025/07/18/11:57:31~2025/07/18/11:57:36,' + \
                           '2025/07/18/12:00:28~2025/07/18/12:00:32,' + \
                           '2025/07/18/12:22:37~2025/07/18/12:22:38,' + \
                           '2025/07/18/12:40:52~2025/07/18/12:40:53,' + \
                           '2025/07/18/12:46:58~2025/07/18/12:47:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~42',
                 timerange='2025/07/18/10:53:46~2025/07/18/10:53:50,' + \
                           '2025/07/18/11:01:16~2025/07/18/11:01:17,' + \
                           '2025/07/18/11:08:28~2025/07/18/11:08:29,' + \
                           '2025/07/18/11:24:04~2025/07/18/11:24:05,' + \
                           '2025/07/18/11:25:43~2025/07/18/11:25:47,' + \
                           '2025/07/18/11:45:19~2025/07/18/11:45:20,' + \
                           '2025/07/18/11:45:37~2025/07/18/11:45:41,' + \
                           '2025/07/18/11:51:06~2025/07/18/11:51:11,' + \
                           '2025/07/18/11:57:36~2025/07/18/11:57:38,' + \
                           '2025/07/18/11:59:07~2025/07/18/11:59:11,' + \
                           '2025/07/18/12:00:28~2025/07/18/12:00:32,' + \
                           '2025/07/18/12:21:52~2025/07/18/12:22:08,' + \
                           '2025/07/18/12:23:40~2025/07/18/12:23:46,' + \
                           '2025/07/18/12:46:58~2025/07/18/12:47:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='38',
                 timerange='2025/07/18/12:05:34~2025/07/18/12:05:41')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='43~44',
                 timerange='2025/07/18/11:01:16~2025/07/18/11:01:17')


    if EB == 'U06_2':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/07/20/13:56:09~2025/07/20/13:56:12,' + \
                           '2025/07/20/14:56:40~2025/07/20/14:56:41')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/07/20/13:06:31~2025/07/20/13:06:32,' + \
                           '2025/07/20/13:36:25~2025/07/20/13:36:26,' + \
                           '2025/07/20/14:10:43~2025/07/20/14:10:44,' + \
                           '2025/07/20/14:28:25~2025/07/20/14:28:26,' + \
                           '2025/07/20/14:36:31~2025/07/20/14:36:32')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/07/20/13:06:25~2025/07/20/13:06:40,' + \
                           '2025/07/20/13:29:46~2025/07/20/13:29:47,' + \
                           '2025/07/20/13:36:25~2025/07/20/13:36:26,' + \
                           '2025/07/20/13:38:00~2025/07/20/13:38:06,' + \
                           '2025/07/20/13:44:04~2025/07/20/13:44:08,' + \
                           '2025/07/20/13:52:28~2025/07/20/13:52:29,' + \
                           '2025/07/20/14:02:58~2025/07/20/14:02:59,' + \
                           '2025/07/20/14:35:28~2025/07/20/14:35:29,' + \
                           '2025/07/20/14:36:30~2025/07/20/14:36:34')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/07/20/13:03:50~2025/07/20/13:06:30')


    if EB == 'U13_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/08/01/12:07:28~2025/08/01/12:07:29,' + \
                           '2025/08/01/12:13:34~2025/08/01/12:13:35,' + \
                           '2025/08/01/12:41:07~2025/08/01/12:41:08,' + \
                           '2025/08/01/13:23:55~2025/08/01/13:23:56,' + \
                           '2025/08/01/13:45:04~2025/08/01/13:45:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/08/01/12:07:52~2025/08/01/12:07:53,' + \
                           '2025/08/01/12:19:13~2025/08/01/12:19:14,' + \
                           '2025/08/01/12:25:40~2025/08/01/12:25:44,' + \
                           '2025/08/01/12:35:10~2025/08/01/12:35:11,' + \
                           '2025/08/01/12:48:31~2025/08/01/12:48:32,' + \
                           '2025/08/01/13:39:28~2025/08/01/13:39:29')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/08/01/12:07:52~2025/08/01/12:07:53,' + \
                           '2025/08/01/12:19:13~2025/08/01/12:19:14,' + \
                           '2025/08/01/12:42:04~2025/08/01/12:42:08,' + \
                           '2025/08/01/13:26:19~2025/08/01/13:26:20,' + \
                           '2025/08/01/13:39:24~2025/08/01/13:39:29')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='38~39',
                 timerange='2025/08/01/12:24:00~2025/08/01/12:27:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/08/01/14:02:10~2025/08/01/14:03:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='23')


    if EB == 'U11_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/08/02/10:05:28~2025/08/02/10:05:29,' + \
                           '2025/08/02/11:21:28~2025/08/02/11:21:29,' + \
                           '2025/08/02/11:27:43~2025/08/02/11:27:44,' + \
                           '2025/08/02/11:48:58~2025/08/02/11:49:00')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/08/02/09:54:37~2025/08/02/09:54:38,' + \
                           '2025/08/02/10:01:04~2025/08/02/10:01:08,' + \
                           '2025/08/02/10:06:46~2025/08/02/10:06:50,' + \
                           '2025/08/02/10:25:37~2025/08/02/10:25:41,' + \
                           '2025/08/02/10:34:19~2025/08/02/10:45:20,' + \
                           '2025/08/02/10:48:52~2025/08/02/10:48:53,' + \
                           '2025/08/02/11:10:07~2025/08/02/11:10:08,' + \
                           '2025/08/02/11:21:37~2025/08/02/11:21:41,' + \
                           '2025/08/02/11:25:10~2025/08/02/11:25:11,' + \
                           '2025/08/02/11:26:04~2025/08/02/11:26:05,' + \
                           '2025/08/02/11:33:52~2025/08/02/11:33:53,' + \
                           '2025/08/02/11:45:58~2025/08/02/11:45:59')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/08/02/09:54:37~2025/08/02/09:54:38,' + \
                           '2025/08/02/09:58:22~2025/08/02/09:58:38,' + \
                           '2025/08/02/09:59:15~2025/08/02/09:59:32,' + \
                           '2025/08/02/10:01:07~2025/08/02/10:01:08,' + \
                           '2025/08/02/10:34:19~2025/08/02/10:34:20,' + \
                           '2025/08/02/10:36:07~2025/08/02/10:36:11,' + \
                           '2025/08/02/10:50:25~2025/08/02/10:50:26,' + \
                           '2025/08/02/11:10:04~2025/08/02/11:10:08,' + \
                           '2025/08/02/11:24:25~2025/08/02/11:24:26,' + \
                           '2025/08/02/11:25:10~2025/08/02/11:25:14,' + \
                           '2025/08/02/11:45:58~2025/08/02/11:45:59')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='41',
                 timerange='2025/08/02/09:54:37~2025/08/02/09:54:38')


    if EB == 'U12_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False, 
                 timerange='2025/08/02/17:07:04~2025/08/02/17:07:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='11',
                 timerange='2025/08/02/15:59:04~2025/08/02/15:59:05')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~37',
                 timerange='2025/08/02/16:25:19~2025/08/02/16:25:24,' + \
                           '2025/08/02/17:17:55~2025/08/02/17:17:59,' + \
                           '2025/08/02/17:20:10~2025/08/02/17:20:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='38,40',
                 timerange='2025/08/02/15:27:25~2025/08/02/15:27:29,' + \
                           '2025/08/02/15:28:34~2025/08/02/15:28:40,' + \
                           '2025/08/02/16:07:28~2025/08/02/16:07:39,' + \
                           '2025/08/02/16:29:16~2025/08/02/16:29:23,' + \
                           '2025/08/02/16:47:58~2025/08/02/16:48:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40',
                 timerange='2025/08/02/16:52:07~2025/08/02/16:52:11')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/08/02/15:52:55~2025/08/02/15:53:08,' + \
                           '2025/08/02/15:53:50~2025/08/02/15:54:06,' + \
                           '2025/08/02/15:55:16~2025/08/02/15:55:24,' + \
                           '2025/08/02/15:56:07~2025/08/02/15:56:20')


    if EB == 'U14_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='6~8',
                 timerange='2025/08/03/10:52:31~2025/08/03/10:52:32')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/08/03/10:15:58~2025/08/03/10:15:59,' + \
                           '2025/08/03/10:24:58~2025/08/03/10:24:59,' + \
                           '2025/08/03/10:51:12~2025/08/03/10:51:28,' + \
                           '2025/08/03/10:52:31~2025/08/03/10:52:32,' + \
                           '2025/08/03/11:00:01~2025/08/03/11:00:02,' + \
                           '2025/08/03/11:01:01~2025/08/03/11:01:05,' + \
                           '2025/08/03/11:14:21~2025/08/03/11:14:26,' + \
                           '2025/08/03/11:22:10~2025/08/03/11:22:17,' + \
                           '2025/08/03/11:39:34~2025/08/03/11:39:41,' + \
                           '2025/08/03/11:41:12~2025/08/03/11:41:17')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='24',
                 timerange='2025/08/03/10:50:40~2025/08/03/10:51:30')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='26',
                 timerange='2025/08/03/11:41:34~2025/08/03/11:41:38')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='36~40',
                 timerange='2025/08/03/10:15:55~2025/08/03/10:15:56,' + \
                           '2025/08/03/10:22:10~2025/08/03/10:22:12,' + \
                           '2025/08/03/10:23:35~2025/08/03/10:23:48,' + \
                           '2025/08/03/10:30:22~2025/08/03/10:30:26,' + \
                           '2025/08/03/10:52:31~2025/08/03/10:52:32,' + \
                           '2025/08/03/11:00:01~2025/08/03/11:00:02,' + \
                           '2025/08/03/11:06:28~2025/08/03/11:06:59,' + \
                           '2025/08/03/11:07:37~2025/08/03/11:07:41,' + \
                           '2025/08/03/11:41:13~2025/08/03/11:41:14')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='39',
                 timerange='2025/08/03/11:39:30~2025/08/03/11:41:40')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40',
                 timerange='2025/08/03/10:49:52~2025/08/03/10:50:00,' + \
                           '2025/08/03/11:13:34~2025/08/03/11:13:35')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='41',
                 timerange='2025/08/03/11:00:01~2025/08/03/11:00:02')


    if EB == 'U15_1':
        flagdata(vis=msfile, mode='manual', flagbackup=False,
                 timerange='2025/08/03/13:03:01~2025/08/03/13:03:02')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='9~11',
                 timerange='2025/08/03/12:42:19~2025/08/03/12:42:20,' + \
                           '2025/08/03/12:43:16~2025/08/03/12:43:20')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='37~40',
                 timerange='2025/08/03/12:42:18~2025/08/03/12:42:24,' + \
                           '2025/08/03/12:43:19~2025/08/03/12:43:20,' + \
                           '2025/08/03/12:51:55~2025/08/03/12:51:56')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='40',
                 timerange='2025/08/03/12:50:10~2025/08/03/12:50:11')

        flagdata(vis=msfile, mode='manual', flagbackup=False, spw='45',
                 timerange='2025/08/03/13:04:10~2025/08/03/13:06:30')



    return
