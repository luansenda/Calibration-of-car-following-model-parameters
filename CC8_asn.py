import os
import pandas as pd
import numpy as np


r =list(range(1,39))
p=list(range(1,39))
for n in range(1, 39):
        file_name = 'F:\\数据分析\\跟驰数据\\跟驰加急停\\01数据截取\\桥7雾天桥梁段\\N' + str(
                    n) + '-7-add加速度与里程-雾天桥梁段.csv'
        df = pd.read_csv(file_name, encoding='gb18030', header=0)
       # ddf = pd.DataFrame(columns=['时间', '坐标', '速度', '限速', '前车速度', '前车距离', '后车速度', '后车距离', '是否与事件车发生碰撞',
                                    #'是否与其他物体碰撞', '是否处于不良天气天气或者桥上', 'VMS', '动态限速', '事件', '100米', '换道', '事件车速度', '事件车距离',
                                    #'加速度', '里程'])
        a = df[(df['速度']<=0.1)&(df['事件车速度']==0)].reset_index()
        #print(df[(df['速度'] <= 0.1) & (df['事件车速度'] == 0)].index[0])
        if len(a)==0:
            b = -1
            r[n - 1] = -1
        else:
            b = a.iloc[0,18]
            c = a.iloc[0,1]
            #if n != [17,23,37]:
            r[n-1] = df.loc[df['时间'] == c].index[0]
        #计算行号
        for f in range(r[n-1],5000):
            an=0
            if (df['加速度'].iloc[f]<=0) & (df['加速度'].iloc[f+1]>0)&(df['加速度'].iloc[f+2]>=0)&(df['加速度'].iloc[f+3]>=0)&(df['加速度'].iloc[f+4]>=0)&(df['加速度'].iloc[f+5]>=0):
               an=df['加速度'].iloc[f+1]
               p[n-1]=an
            if an!=0:
                break


print(p)
df = pd.DataFrame(p, columns=['启动加速度'])
df.to_csv('F:\\数据分析\\跟驰数据\\跟驰加急停\\01数据截取\\生心理指标\\雾天桥梁段\\CC8.csv', encoding='gb18030',index=False)

