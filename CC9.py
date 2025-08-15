import os
import pandas as pd
import numpy as np


for n in range(1, 39):
        file_name = 'F:\\数据分析\\跟驰数据\\跟驰加急停\\01数据截取\\桥7雾天桥梁段\\N' + str(
                    n) + '-7-add加速度与里程-雾天桥梁段.csv'
        # print(file_name)
# file_name='C:\\Users\\Administrator\\Desktop\\桥梁风险防控\\我的实验\\实验数据\\VISSIM仿真参数标定 - 副本\\N2-1\\N2-1-雾天开始跟驰.csv'
        df=pd.read_csv(file_name,encoding='gb18030',header=0)
        ddf = pd.DataFrame(columns=['时间','坐标','速度','限速','前车速度','前车距离','后车速度','后车距离','是否与事件车发生碰撞',
                     '是否与其他物体碰撞','是否处于不良天气天气或者桥上','VMS','动态限速','事件','100米','换道','事件车速度','事件车距离','加速度','里程'])
        junzhi = pd.DataFrame()
        m=0
        for j in range(len(df)):  # len(df)为返回df这个文件中的行数
            s = df.loc[j, '速度']
            a = df.loc[j, '加速度']
            if float(s) > 80:
                if float(a) > 0:
                    ddf.loc[m, :] = df.loc[j, :]
                    m = m + 1
                else:
                    pass
            else:
                 pass
        ddf['加速度均值'] = ddf['加速度'].mean()
        if n==1:
            df1 = pd.DataFrame([ddf['加速度'].mean()], columns=['加速度均值'])
        else:
            df2 = pd.DataFrame([ddf['加速度'].mean()], columns=['加速度均值'])
            df1 = pd.concat([df1 , df2])

        #ddf.to_csv('F:\\数据分析\\跟驰数据\\跟驰加急停\\01数据截取\\桥3基本段80\\N' + str(n) + '加速度与里程-速度高于80且加速度大于0.csv', encoding='gb18030',index=False)
print(df1)
df1.to_csv('F:\\数据分析\\跟驰数据\\跟驰加急停\\01数据截取\\生心理指标\\雾天桥梁段\\CC9.csv', encoding='gb18030',index=False)


