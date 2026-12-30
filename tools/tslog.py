# tslog — append timestamped log entries with REAL utc time; kills clock-drift mislabeling
# usage: python tools/tslog.py <logfile> <entry text...>
import sys,time,os
def stamp():return time.strftime('%Y-%m-%d %H:%M UTC',time.gmtime())
def append(path,entry):
 with open(path,'a',encoding='utf-8') as f:
  f.write(f"\n## {stamp()} — {entry}\n")
if __name__=='__main__':
 append(sys.argv[1],' '.join(sys.argv[2:]))
 print('logged at',stamp())
