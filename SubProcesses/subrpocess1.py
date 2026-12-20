import subprocess

result1=subprocess.run(["g++","Add.cpp"],capture_output=True,text=True)
result2=subprocess.run(["./a.out","5","7"],capture_output=True,text=True)

print(result1.stdout)
print(result2.stdout)