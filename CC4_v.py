import os
import pandas as pd
import numpy as np


vn=[]
v1=[]
a=list(range(1,39))
b=list(range(1,39))
hn=list(range(1,39))
for n in range(1, 39):
        file_name = 'F:\\数据分析\\跟驰数据\\跟驰加急停\\01数据截取\\桥7雾天桥梁段\\N' + str(
                    n) + '-7-add加速度与里程-雾天桥梁段.csv'
        df = pd.read_csv(file_name, encoding='gb18030', header=0)
        a0 = df[(df['速度'] <= 0.1) & (df['事件车速度'] == 0)].reset_index()

        if len(a0) == 0:
                b0 = -1
                a.append(-1)
                b.append(-1)
                v1.append(-1)
                hn.append(-1)

        else:
                b0 = a0.iloc[0, 18]
                c0 = a0.iloc[0, 1]

                #与前车速度差vn 先绝对值再均值
                df1 = df['速度'][df['时间'] <= c0]
                df2 = df['事件车速度']
                #v=df1-df2
                #ac = abs(df['加速度'][df['时间'] <= c0].mean())
                #vn.append(v)

                # 每位驾驶员速度差的最小值（CC4）大小值（CC5）
                c = df1-df2
                a1 = min(c)
                a.append(a1)
                #a[n - 1] = a1
                b1 = max(c)
                b.append(b1)
                #b[n - 1] = b1

                #CC2中用到的每个驾驶员的速度均值 v1
                v0 = df1.mean()
                v1.append(v0)

                #CC6中驾驶员跟随时速度标准差
                h = df['速度'][df['时间'] <= c0].std()
                hn.append(h)
                #hn[n-1] = h

#print(hn)
#print(a,b)
ddf = pd.DataFrame(a,columns=['速度差最小值'])
#ddf['速度差最小值']=a
ddf['速度差最大值']=b
ddf['速度标准差']=hn
ddf['速度均值']=v1
ddf.to_excel('F:\\数据分析\\跟驰数据\\跟驰加急停\\01数据截取\\生心理指标\\雾天桥梁段\\CC4.xlsx', index=False)

