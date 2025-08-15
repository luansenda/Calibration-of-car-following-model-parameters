import os
import pandas as pd
import numpy as np


for n in range(1, 39):
        file_name = 'F:\\广西长下坡\\13-数据分析\\长大下坡实验数据\\01晴天\\01高风险区域\\C-1\\N' + str(
                    n) + '-C-1-高风险区域.csv'
        df = pd.read_csv(file_name, encoding='gb18030', header=0)
       # ddf = pd.DataFrame(columns=['时间', '坐标', '速度', '限速', '前车速度', '前车距离', '后车速度', '后车距离', '是否与事件车发生碰撞',
                                    #'是否与其他物体碰撞', '是否处于不良天气天气或者桥上', 'VMS', '动态限速', '事件', '100米', '换道', '事件车速度', '事件车距离',
                                    #'加速度', '里程'])
        a = df[(df['Speed/X']<=0.1)&(df['Veh0_front_speed']==0)].reset_index()
        #print(df[(df['速度'] <= 0.1) & (df['事件车速度'] == 0)].index[0])
        if len(a)==0:
            b = -1
        else:
            b = a.iloc[0,18]
            c = a.iloc[0,1]

        if n==1:
            df1 = pd.DataFrame([[b,c]], columns=['停车间距','停车时间'])
        else:
            df2 = pd.DataFrame([[b,c]], columns=['停车间距','停车时间'])
            df1 = pd.concat([df1 , df2])
print(df1)
df1.to_csv('F:\\广西长下坡\\13-数据分析\\长大下坡实验数据\\01晴天\\01高风险区域\\C1CC0.csv', encoding='gb18030',index=False)

