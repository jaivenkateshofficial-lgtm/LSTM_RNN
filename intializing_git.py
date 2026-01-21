import os
import subprocess

with open(".gitignore",'w') as file:
    file.write(".venv/\n")

repo_link=input("give the repo link here")

subprocess.run("git init",shell=True)
subprocess.run("git add .",shell=True)
subprocess.run('git commit -m "first commit"',shell=True)
subprocess.run("git branch -M main",shell=True)
subprocess.run(f'git remote add origin {repo_link}',shell=True)
subprocess.run("git push -u origin main",shell=True)