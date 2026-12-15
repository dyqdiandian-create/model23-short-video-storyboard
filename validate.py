#!/usr/bin/env python3
"""wdd: storyboard duration/line checker. No network."""
import re,sys,json
def check(text):
 secs=[float(x) for x in re.findall(r"\|\s*(\d+(?:\.\d+)?)\s*秒",text)]
 return {"shots":len(secs),"total_seconds":sum(secs),"in_60_90":60<=sum(secs)<=90}
if __name__=="__main__": print(json.dumps(check(sys.stdin.read()),ensure_ascii=False))
